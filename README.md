<picture>
  <source media="(prefers-color-scheme: dark)" srcset="pictures/header-dark.svg">
  <img src="pictures/header-light.svg" width="100%" alt="Md Arifur Rahman, AI Test and Automation Engineer in Erlangen, Germany">
</picture>

I test software for machines: cars, radar, medical scanners and electric drives. I started in test engineering in 2017, and today I also build and test AI. I live in Erlangen, Germany.

**Contact:** [LinkedIn](https://www.linkedin.com/in/arifur-rahman-77154b201/), [E-mail](mailto:engr.rahmanarifur@gmail.com)

## Projects

16 projects, 15 of them are tested on GitHub after each change. Each project has automated tests and an honest list of its limits. I build them step by step with the help of AI tools.

### AI projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/build-ai-model-and-agent_advanced"><img src="pictures/project-build-ai-model-and-agent_advanced.png" width="100%" alt="The loop of an agent: question, language model, tool with guards, result, answer"></a>
<h3><a href="https://github.com/engrarifse/build-ai-model-and-agent_advanced">How to build an AI model and an AI agent</a></h3>
Professional guide: how to build, test, release and monitor an AI model and an AI agent. MLflow, Optuna, LangGraph, MCP, DeepEval, Docker.<br><br>
<a href="https://github.com/engrarifse/build-ai-model-and-agent_advanced/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/build-ai-model-and-agent_advanced/actions/workflows/tests.yml/badge.svg" alt="Test run of How to build an AI model and an AI agent"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/build-ai-model-and-agent_beginner"><img src="pictures/project-build-ai-model-and-agent_beginner.png" width="100%" alt="The loop of an agent: question, language model, tool with guards, result, answer"></a>
<h3><a href="https://github.com/engrarifse/build-ai-model-and-agent_beginner">How to build an AI model and an AI agent</a></h3>
How to build, test and document an AI model and an AI agent from scratch. Two step by step guides in simple words with Python code.<br><br>
<a href="https://github.com/engrarifse/build-ai-model-and-agent_beginner/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/build-ai-model-and-agent_beginner/actions/workflows/tests.yml/badge.svg" alt="Test run of How to build an AI model and an AI agent"></a>
</td>
</tr>
</table>

| Project | What it does | Tests |
|---|---|---|
| [AI fleet monitor](https://github.com/engrarifse/ai-fleet-monitor) | Checks all AI agents and AI models of a company and tells the manager in simple words when something is wrong. Python, MCP, FastAPI, statistics, Docker. | <a href="https://github.com/engrarifse/ai-fleet-monitor/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-fleet-monitor/actions/workflows/tests.yml/badge.svg" alt="Test run of AI fleet monitor"></a> |
| [AI agent release gate](https://github.com/engrarifse/ai-agent-release-gate) | Decides if an AI agent is good enough for release: checks its actions, its tool calls and repeated runs. Python, MCP, LangGraph, Playwright TypeScript. | <a href="https://github.com/engrarifse/ai-agent-release-gate/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-agent-release-gate/actions/workflows/tests.yml/badge.svg" alt="Test run of AI agent release gate"></a> |
| [AI test case writer](https://github.com/engrarifse/ai-test-case-writer) | AI writes test cases from requirements, rules find the gaps, and a person approves them. Measured with local LLMs and planted bugs. | <a href="https://github.com/engrarifse/ai-test-case-writer/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-test-case-writer/actions/workflows/tests.yml/badge.svg" alt="Test run of AI test case writer"></a> |
| [Machine health agent](https://github.com/engrarifse/machine-health-agent) | Deep learning predicts the remaining life of engines, and an AI agent explains it with tools, handbook search and safety checks. PyTorch, ONNX, FastAPI, MCP. | <a href="https://github.com/engrarifse/machine-health-agent/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/machine-health-agent/actions/workflows/tests.yml/badge.svg" alt="Test run of Machine health agent"></a> |
| [Camera health monitor](https://github.com/engrarifse/camera-health-monitor) | A small neural network finds dirt, water, blur and a tilted camera in road pictures. PyTorch, ONNX, tests against requirements. | <a href="https://github.com/engrarifse/camera-health-monitor/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/camera-health-monitor/actions/workflows/tests.yml/badge.svg" alt="Test run of Camera health monitor"></a> |
| [AI assistant test suite](https://github.com/engrarifse/ai-assistant-test-suite) | Automated tests for an AI assistant: accuracy, hallucinations, safety and prompt injection. Python, pytest, Playwright, DeepEval. | <a href="https://github.com/engrarifse/ai-assistant-test-suite/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-assistant-test-suite/actions/workflows/tests.yml/badge.svg" alt="Test run of AI assistant test suite"></a> |
| [AI inbox automation](https://github.com/engrarifse/ai-inbox-automation) | Sorts customer e-mails with AI, answers simple ones and gives the rest to a person with a draft. n8n, Python, FastAPI, local LLM. | <a href="https://github.com/engrarifse/ai-inbox-automation/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-inbox-automation/actions/workflows/tests.yml/badge.svg" alt="Test run of AI inbox automation"></a> |
| [ADAS camera test bench](https://github.com/engrarifse/adas-camera-test-bench) | ADAS front camera test bench: traffic sign and traffic light recognition in simulated drives, tested against requirements. Python, PyTorch, ONNX, OpenSCENARIO, CAN. | <a href="https://github.com/engrarifse/adas-camera-test-bench/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/adas-camera-test-bench/actions/workflows/tests.yml/badge.svg" alt="Test run of ADAS camera test bench"></a> |
| [Perception test suite](https://github.com/engrarifse/perception-test-suite) | Tests for an AI model that finds pedestrians and vehicles in camera images: fixed requirements, image errors and repeatable results. Python, pytest, YOLOX. | no test run on GitHub |

### Test automation for machines

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/edrive-integration-bench"><img src="pictures/project-edrive-integration-bench.png" width="100%" alt="Torque, voltage and contactor when a high voltage plug opens: the torque is gone after 52 ms, the contactor opens after 68 ms, and the voltage is below 60 V after 534 ms"></a>
<h3><a href="https://github.com/engrarifse/edrive-integration-bench">E-drive integration bench</a></h3>
Integration tests for a virtual high voltage e-drive: CAN, safety states, WLTC range, Azure DevOps and Codebeamer.<br><br>
<a href="https://github.com/engrarifse/edrive-integration-bench/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/edrive-integration-bench/actions/workflows/tests.yml/badge.svg" alt="Test run of E-drive integration bench"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/radar-test-pipeline"><img src="pictures/project-radar-test-pipeline.svg" width="100%" alt="Distance error over 14 nights: it doubles in night 6, but stays below the limit until night 12"></a>
<h3><a href="https://github.com/engrarifse/radar-test-pipeline">Radar test pipeline</a></h3>
Nightly tests for the software of a long range car radar: signal generator with SCPI, regression tests, YAML jobs, Jenkins pipeline and a search for slow changes.<br><br>
<a href="https://github.com/engrarifse/radar-test-pipeline/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/radar-test-pipeline/actions/workflows/tests.yml/badge.svg" alt="Test run of Radar test pipeline"></a>
</td>
</tr>
</table>

| Project | What it does | Tests |
|---|---|---|
| [CT image pipeline load test](https://github.com/engrarifse/ct-pipeline-load-test) | Load tests for the image nodes of a virtual CT scanner: throughput, latency, image quality, node breakdown, Jira and Confluence reports. | <a href="https://github.com/engrarifse/ct-pipeline-load-test/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ct-pipeline-load-test/actions/workflows/tests.yml/badge.svg" alt="Test run of CT image pipeline load test"></a> |
| [Device update test bench](https://github.com/engrarifse/device-update-test-bench) | Tests firmware updates, power cuts and restarts of virtual devices with pytest, Robot Framework, SNMPv3 and SSH. | <a href="https://github.com/engrarifse/device-update-test-bench/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/device-update-test-bench/actions/workflows/tests.yml/badge.svg" alt="Test run of Device update test bench"></a> |

### Master thesis

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/fso-network-optimizer"><img src="pictures/project-fso-network-optimizer.png" width="100%" alt="The same network without and with turbulence: 18 of 60 links are lost, and the traffic takes other ways"></a>
<h3><a href="https://github.com/engrarifse/fso-network-optimizer">Free space optical network optimizer</a></h3>
Routing and resource allocation for free space optical networks in air turbulence. Dual decomposition in Python, checked against a general solver. Master thesis topic.<br><br>
<a href="https://github.com/engrarifse/fso-network-optimizer/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/fso-network-optimizer/actions/workflows/tests.yml/badge.svg" alt="Test run of Free space optical network optimizer"></a>
</td>
</tr>
</table>

The badge shows the last test run on GitHub.

## Tools in these projects

The number says in how many projects I use the tool.

| | |
|---|---|
| **AI and data** | <img src="https://img.shields.io/badge/NumPy-9-013243?logo=numpy&amp;logoColor=white" alt="NumPy: 9"> <img src="https://img.shields.io/badge/ONNX-4-005CED?logo=onnx&amp;logoColor=white" alt="ONNX: 4"> <img src="https://img.shields.io/badge/MCP-3-444444" alt="MCP: 3"> <img src="https://img.shields.io/badge/OpenCV-3-5C3EE8?logo=opencv&amp;logoColor=white" alt="OpenCV: 3"> <img src="https://img.shields.io/badge/PyTorch-3-EE4C2C?logo=pytorch&amp;logoColor=white" alt="PyTorch: 3"> <img src="https://img.shields.io/badge/SciPy-2-0B5394?logo=scipy&amp;logoColor=white" alt="SciPy: 2"> <img src="https://img.shields.io/badge/CVXPY-1-3A6B35" alt="CVXPY: 1"> <img src="https://img.shields.io/badge/MATLAB-1-B5540F" alt="MATLAB: 1"> <img src="https://img.shields.io/badge/MLflow-1-0194E2?logo=mlflow&amp;logoColor=white" alt="MLflow: 1"> <img src="https://img.shields.io/badge/scikit--learn-1-C96A00?logo=scikitlearn&amp;logoColor=white" alt="scikit-learn: 1"> |
| **Testing** | <img src="https://img.shields.io/badge/pytest-14-0A9EDC?logo=pytest&amp;logoColor=white" alt="pytest: 14"> <img src="https://img.shields.io/badge/Hypothesis-8-5B4B8A" alt="Hypothesis: 8"> <img src="https://img.shields.io/badge/Playwright-2-2EAD33" alt="Playwright: 2"> <img src="https://img.shields.io/badge/DeepEval-1-6B3FA0" alt="DeepEval: 1"> <img src="https://img.shields.io/badge/Locust-1-2C7A4B" alt="Locust: 1"> <img src="https://img.shields.io/badge/Robot%20Framework-1-000000?logo=robotframework&amp;logoColor=white" alt="Robot Framework: 1"> |
| **Machines** | <img src="https://img.shields.io/badge/CAN%20bus-3-1F5F8B" alt="CAN bus: 3"> <img src="https://img.shields.io/badge/DBC%20files-2-1F5F8B" alt="DBC files: 2"> <img src="https://img.shields.io/badge/SCPI%20instruments-1-1F5F8B" alt="SCPI instruments: 1"> <img src="https://img.shields.io/badge/Serial%20port-1-1F5F8B" alt="Serial port: 1"> <img src="https://img.shields.io/badge/SNMP-1-1F5F8B" alt="SNMP: 1"> <img src="https://img.shields.io/badge/SSH-1-1F5F8B" alt="SSH: 1"> <img src="https://img.shields.io/badge/UDS%20diagnostics-1-1F5F8B" alt="UDS diagnostics: 1"> |
| **Delivery** | <img src="https://img.shields.io/badge/GitHub%20Actions-15-2088FF?logo=githubactions&amp;logoColor=white" alt="GitHub Actions: 15"> <img src="https://img.shields.io/badge/Docker-5-2496ED?logo=docker&amp;logoColor=white" alt="Docker: 5"> <img src="https://img.shields.io/badge/FastAPI-5-05857A?logo=fastapi&amp;logoColor=white" alt="FastAPI: 5"> <img src="https://img.shields.io/badge/Azure%20DevOps-2-0062AD" alt="Azure DevOps: 2"> <img src="https://img.shields.io/badge/Jenkins-2-B3382C?logo=jenkins&amp;logoColor=white" alt="Jenkins: 2"> |

## Publications

- A. Kannan, K. G. Venkatesan, A. Stagkopoulou, S. Li, S. Krishnan, **A. Rahman**: A Novel Cloud Intrusion Detection System Using Feature Selection and Classification. International Journal of Intelligent Information Technologies 11(4), pages 1 to 15, 2015. [doi.org/10.4018/IJIIT.2015100101](https://doi.org/10.4018/IJIIT.2015100101)<br>
  Machine learning finds attacks in cloud systems: a decision tree that works with 13 selected features instead of 29.
- M. M. K. Nipun, S. Roy, A. Korishe, M. H. Maruf, **M. A. Rahman**: Ultra-low power Digital System Design using Sub-threshold logic styles. IEEE Symposium on Industrial Electronics and Applications (ISIEA), pages 109 to 113, 2011. [doi.org/10.1109/ISIEA.2011.6108678](https://doi.org/10.1109/ISIEA.2011.6108678)<br>
  Digital circuits with a supply voltage down to 0.4 V, simulated in 45 nm and 65 nm technology.

More: [Google Scholar](https://scholar.google.com/citations?user=g6gDsSMAAAAJ), [ORCID](https://orcid.org/0009-0001-1901-5208)

**Research interests:** testing of AI systems, reliable perception in machines, fault detection in sensor data.

## What I did in my jobs

| Field | My work |
|---|---|
| AI | Training and evaluation of computer vision models |
| Electric drives | Integration tests for high voltage e-drives with EXAM, rest-bus simulation, CAN, Azure DevOps and Codebeamer |
| Long range radar | Automated tests and data analysis in Python, regression tests, nightly builds with Jenkins |
| Medical scanners | Throughput and load tests for computed tomography, old tests moved to Python |
| Front cameras in cars | Tests with Python and CAPL, requirements in DOORS, ISO 26262 |

- **Certificate:** ISTQB Certified Tester, Foundation Level. I am learning for ISTQB AI Testing.
- **Degree:** M.Sc. Electrical Engineering, Linköping University, Sweden
- **Languages:** English C1, German B1, Bengali

<sub>This page writes itself. [A small Python program](update_profile.py) reads my repositories every six hours and updates the projects, pictures and tools.</sub>
