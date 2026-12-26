"""Writes README.md from template.md and the public repositories. Only the Python standard library is needed.

A new repository appears by itself. Its text is the About text on GitHub, or the first sentences of its README.
If GitHub does not answer, the old page stays as it is.
"""
import html
import json
import os
import re
import sys
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from fnmatch import fnmatch
from functools import partial
from pathlib import Path

ROOT = Path(__file__).parent
CARDS = 2         # in each part
AI_TOOLS = {"PyTorch", "ONNX", "scikit-learn", "MLflow", "MCP", "DeepEval"}
PICTURES = (".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif")
# name on the page: (what to look for in requirements.txt or in the file names, colour, logo)
TOOLS = {
    "AI and data": {"PyTorch": ("torch", "EE4C2C", "pytorch"), "ONNX": ("onnxruntime", "005CED", "onnx"), "OpenCV": ("opencv-python opencv-python-headless", "5C3EE8", "opencv"), "scikit-learn": ("scikit-learn", "C96A00", "scikitlearn"),
                    "MLflow": ("mlflow", "0194E2", "mlflow"), "MCP": ("mcp", "444444", ""), "NumPy": ("numpy", "013243", "numpy"), "SciPy": ("scipy", "0B5394", "scipy"), "CVXPY": ("cvxpy", "3A6B35", ""), "MATLAB": ("file:*.m", "B5540F", "")},
    "Testing": {"pytest": ("pytest", "0A9EDC", "pytest"), "Hypothesis": ("hypothesis", "5B4B8A", ""), "Robot Framework": ("robotframework", "000000", "robotframework"), "Playwright": ("playwright", "2EAD33", ""),
                "Locust": ("locust", "2C7A4B", ""), "DeepEval": ("deepeval", "6B3FA0", "")},
    "Machines": {"CAN bus": ("python-can", "1F5F8B", ""), "DBC files": ("cantools", "1F5F8B", ""), "UDS diagnostics": ("udsoncan", "1F5F8B", ""), "SCPI instruments": ("pyvisa", "1F5F8B", ""), "SNMP": ("pysnmp", "1F5F8B", ""),
                 "SSH": ("asyncssh", "1F5F8B", ""), "Serial port": ("pyserial", "1F5F8B", "")},
    "Delivery": {"GitHub Actions": ("file:.github/workflows/", "2088FF", "githubactions"), "Azure DevOps": ("file:azure-pipelines.yml", "0062AD", ""), "Jenkins": ("file:Jenkinsfile", "B3382C", "jenkins"),
                 "Docker": ("file:Dockerfile", "2496ED", "docker"), "FastAPI": ("fastapi", "05857A", "fastapi")},
}


class EmptyRepository(Exception):
    """There is no commit in it yet."""


class NoAnswer(Exception):
    """GitHub did not answer, so nothing may be changed."""


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "profile-page"})
    if url.startswith("https://api.github.com/") and (token := os.environ.get("GITHUB_TOKEN")):    # GitHub makes this token for each run
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            return answer.read()
    except (urllib.error.URLError, TimeoutError) as error:
        if getattr(error, "code", None) == 409:       # the size that GitHub gives is still 0 right after a push, so only this is sure
            raise EmptyRepository(url) from error
        raise NoAnswer(f"{url}: {error}") from error


def first_text(readme):
    """The first normal paragraph of a README."""
    readme = re.sub(r"```.*?```|<!--.*?-->", "", readme, flags=re.S)
    for part in re.split(r"\n\s*\n", readme):
        if part.strip() and not re.match(r"\s*(#|!\[|\[!\[|<|\||[-*>] |\*)", part):
            return " ".join(part.split())
    return ""


def shorten(text, most=260):
    """Whole sentences if possible. Links and other Markdown become normal text."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)|[`*]", r"\1", text or "").strip()
    if len(text) <= most:
        return text
    sentences, out = re.split(r"(?<=[.!?]) ", text), ""
    for sentence in sentences:
        if len(out) + len(sentence) > most:
            break
        out = f"{out} {sentence}".strip()
    return out or text[:most].rsplit(" ", 1)[0].rstrip(",:;") + " ..."


def first_picture(readme, files):
    """The first picture in the README that lies in the repository: (path, description)"""
    for alt, path in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", readme):
        if (path := path.removeprefix("./")) in files and path.lower().endswith(PICTURES):
            return path, alt
    return None


def packages(text):
    return {m[0].lower().replace("_", "-") for line in text.splitlines() if (m := re.match(r"[A-Za-z0-9][\w.-]*", line.strip()))}


def tools_of(files, needs):
    found = set()
    for group in TOOLS.values():
        for name, (mark, _, _) in group.items():
            if mark.startswith("file:"):
                mark = mark[5:]
                if any(f.startswith(mark) if mark.endswith("/") else fnmatch(Path(f).name, mark) for f in files):
                    found.add(name)
            elif needs & set(mark.split()):
                found.add(name)
    return found


def raw_file(get, folder, path):
    return get(folder + urllib.parse.quote(path))


def read_repositories(settings, get=fetch):
    user, out, page = settings["user"], [], 1
    while True:
        part = json.loads(get(f"https://api.github.com/users/{user}/repos?per_page=100&page={page}"))
        out += part
        if len(part) < 100:
            break
        page += 1
    projects = []
    for repo in out:
        name = repo["name"]
        if repo["fork"] or repo["archived"] or repo["private"] or name.lower() == user.lower() or name in settings["hide"]:
            continue
        if name not in settings["ai"] + settings["machines"] + settings["thesis"] and repo["created_at"][:10] < str(settings["since"]):
            continue
        branch = urllib.parse.quote(repo["default_branch"])
        try:
            files = [f["path"] for f in json.loads(get(f"https://api.github.com/repos/{user}/{name}/git/trees/{branch}?recursive=1"))["tree"] if f["type"] == "blob"]
        except EmptyRepository:
            continue
        raw = partial(raw_file, get, f"https://raw.githubusercontent.com/{user}/{name}/{branch}/")
        readme = raw("README.md").decode("utf-8", "replace") if "README.md" in files else ""
        needs = set().union(*(packages(raw(f).decode("utf-8", "replace")) for f in files if re.fullmatch(r"requirements[\w-]*\.txt", f)))
        picture = first_picture(readme, files)
        workflow = next((f for f in ("tests.yml", "tests.yaml", "ci.yml") if f".github/workflows/{f}" in files), None)
        title = re.search(r"^# (.+)$", readme, re.M)
        projects.append({"name": name, "title": title[1].strip() if title else name, "url": f"https://github.com/{user}/{name}", "text": shorten(repo["description"] or first_text(readme)), "created": repo["created_at"],
                         "tools": tools_of(files, needs), "workflow": workflow, "picture": picture and (picture[0], picture[1], partial(raw, picture[0]))})
    if not projects:
        raise NoAnswer("no repository found")
    return sorted(projects, key=lambda p: p["created"], reverse=True)


def safe(text):
    return html.escape(text, quote=True).replace("|", "&#124;").replace("\n", " ")


def badge(project):
    if not project["workflow"]:
        return "no test run on GitHub"
    address = f"{project['url']}/actions/workflows/{project['workflow']}"
    return f'<a href="{address}"><img src="{address}/badge.svg" alt="Test run of {safe(project["title"])}"></a>'


def is_ai(project):
    return bool(AI_TOOLS & project["tools"]) or bool(re.search(r"\b(AI|LLM|agent|machine learning)\b", project["title"] + " " + project["text"], re.I))


def sort(projects, settings):
    """(AI projects, other projects, thesis). New ones come first, then the order of the lists in profile.toml."""
    known = settings["ai"] + settings["machines"] + settings["thesis"]
    new = [p for p in projects if p["name"] not in known]
    by_name = {p["name"]: p for p in projects}
    listed = lambda names: [by_name[n] for n in names if n in by_name]      # noqa: E731
    return [p for p in new if is_ai(p)] + listed(settings["ai"]), [p for p in new if not is_ai(p)] + listed(settings["machines"]), listed(settings["thesis"])


def section(projects, folder):
    """Two projects with a picture as cards, the others in a table."""
    cards = [p for p in projects if p["picture"]][:CARDS]
    others = [p for p in projects if p not in cards]
    return "\n\n".join(([cards_html(cards, folder)] if cards else []) + ([table(others)] if others else [])) or "More projects will follow."


def cards_html(cards, folder):
    """Two cards in each row. The pictures are copied, so the page never shows an empty frame."""
    folder.mkdir(exist_ok=True)
    cells = []
    for p in cards:
        path, alt, load = p["picture"]
        file = folder / f"project-{p['name']}{Path(path).suffix.lower()}"
        data = load()
        if not file.exists() or file.read_bytes() != data:
            file.write_bytes(data)
        cells.append(f'<td width="50%" valign="top">\n<a href="{p["url"]}"><img src="pictures/{file.name}" width="100%" alt="{safe(alt)}"></a>\n<h3><a href="{p["url"]}">{safe(p["title"])}</a></h3>\n{safe(p["text"])}<br><br>\n{badge(p)}\n</td>')
    return "<table>\n" + "\n".join("<tr>\n" + "\n".join(cells[i:i + 2]) + "\n</tr>" for i in range(0, len(cells), 2)) + "\n</table>"


def table(projects):
    return "\n".join(["| Project | What it does | Tests |", "|---|---|---|", *(f"| [{safe(p['title'])}]({p['url']}) | {safe(p['text'])} | {badge(p)} |" for p in projects)])


def shield(label, value, colour, logo=""):
    part = lambda t: urllib.parse.quote(t.replace("-", "--").replace("_", "__"), safe="")      # noqa: E731
    return f'<img src="https://img.shields.io/badge/{part(label)}-{part(value)}-{colour}{f"?logo={logo}&amp;logoColor=white" if logo else ""}" alt="{safe(label)}: {safe(value)}">'


def tools_html(projects):
    lines = ["The number says in how many projects I use the tool.", "", "| | |", "|---|---|"]
    for title, group in TOOLS.items():
        counted = sorted(((sum(name in p["tools"] for p in projects), name) for name in group), key=lambda c: (-c[0], c[1].lower()))
        marks = [shield(name, str(n), group[name][1], group[name][2]) for n, name in counted if n]
        if marks:
            lines.append(f"| **{title}** | {' '.join(marks)} |")
    return "\n".join(lines)


def contact(settings):
    out = []
    if settings["linkedin"].startswith("https://"):
        out.append(f"[LinkedIn]({settings['linkedin']})")
    if "@" in settings["email"]:
        out.append(f"[E-mail](mailto:{settings['email']})")
    return "**Contact:** " + ", ".join(out) if out else ""


def page(template, settings, projects, folder):
    first, second, thesis = sort(projects, settings)
    running = sum(bool(p["workflow"]) for p in projects)
    parts = {"contact": contact(settings), "count": f"{len(projects)} projects, {running} of them are tested on GitHub after each change.", "ai": section(first, folder), "machines": section(second, folder), "thesis": section(thesis, folder), "tools": tools_html(projects)}
    for old in folder.glob("project-*"):
        if f"pictures/{old.name}" not in parts["ai"] + parts["machines"] + parts["thesis"]:
            old.unlink()
    text = re.sub(r"\{\{(\w+)\}\}", lambda m: parts[m[1]], template)
    return re.sub(r"\n{3,}", "\n\n", text)


def main(root=ROOT, get=fetch):
    settings = tomllib.loads((root / "profile.toml").read_text(encoding="utf-8"))
    try:
        projects = read_repositories(settings, get)
        text = page((root / "template.md").read_text(encoding="utf-8"), settings, projects, root / "pictures")
    except NoAnswer as error:
        print(f"Nothing changed. {error}")
        return 1
    target = root / "README.md"
    if target.exists() and target.read_text(encoding="utf-8") == text:
        print("Nothing new")
    else:
        target.write_text(text, encoding="utf-8", newline="\n")
        print(f"README.md written, {len(projects)} projects")
    return 0


if __name__ == "__main__":
    sys.exit(main())
