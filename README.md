<picture>
  <source media="(prefers-color-scheme: dark)" srcset="pictures/header-dark.svg">
  <img src="pictures/header-light.svg" width="100%" alt="Md Arifur Rahman, test automation and AI engineer in Erlangen, Germany">
</picture>

I test software for machines: cars, radar, medical scanners and electric drives. I have worked in test engineering for nearly eight years, and today I also build and test AI. I live in Erlangen, Germany.

**Contact:** [LinkedIn](https://www.linkedin.com/in/arifur-rahman-77154b201/), [E-mail](mailto:engr.rahmanarifur@gmail.com)

## Projects

10 projects, 9 of them are tested on GitHub after each change. Each project has requirements, automated tests and an honest list of its limits. I build them step by step with the help of AI tools.

### AI projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/machine-health-agent"><img src="pictures/project-machine-health-agent.png" width="100%" alt="The life of one engine: the prediction follows the truth, and the network for unusual engines gives an alarm long before the end"></a>
<h3><a href="https://github.com/engrarifse/machine-health-agent">Machine health agent</a></h3>
Deep learning predicts how many flights an aircraft engine can still make. An AI agent then answers questions about the fleet: it asks the networks, reads the maintenance handbook, prepares work orders and has every answer checked before a person sees it.<br><br>
<a href="https://github.com/engrarifse/machine-health-agent/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/machine-health-agent/actions/workflows/tests.yml/badge.svg" alt="Test run of Machine health agent"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/camera-health-monitor"><img src="pictures/project-camera-health-monitor.jpg" width="100%" alt="Six road pictures with drawn faults and the answers of the network"></a>
<h3><a href="https://github.com/engrarifse/camera-health-monitor">Camera health monitor</a></h3>
A camera in a car must notice when it cannot see well. This project trains a small neural network with real road pictures. It finds dirt, water drops, blur, sensor stripes and a tilted camera, and shows where the view is covered.<br><br>
<a href="https://github.com/engrarifse/camera-health-monitor/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/camera-health-monitor/actions/workflows/tests.yml/badge.svg" alt="Test run of Camera health monitor"></a>
</td>
</tr>
</table>

| Project | What it does | Tests |
|---|---|---|
| [AI assistant test suite](https://github.com/engrarifse/ai-assistant-test-suite) | Automated tests for an AI assistant that answers questions from a product manual. The tests measure if the answers are right, if the assistant invents facts, if it can be tricked, and if a model is good enough for release. | <a href="https://github.com/engrarifse/ai-assistant-test-suite/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-assistant-test-suite/actions/workflows/tests.yml/badge.svg" alt="Test run of AI assistant test suite"></a> |
| [AI inbox automation](https://github.com/engrarifse/ai-inbox-automation) | Sorts customer e-mails with AI, answers the simple ones, and gives everything else to a person with a finished draft. Built with n8n, Python, FastAPI and a language model that can run on your own computer. English and German. | <a href="https://github.com/engrarifse/ai-inbox-automation/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ai-inbox-automation/actions/workflows/tests.yml/badge.svg" alt="Test run of AI inbox automation"></a> |
| [ADAS camera test bench](https://github.com/engrarifse/adas-camera-test-bench) | Tests a front camera function that recognises traffic signs and traffic lights. A simulated car drives through a scenario, the camera image goes to a detector, and the output is checked against requirements. Everything runs on a normal computer. | <a href="https://github.com/engrarifse/adas-camera-test-bench/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/adas-camera-test-bench/actions/workflows/tests.yml/badge.svg" alt="Test run of ADAS camera test bench"></a> |
| [Perception test suite](https://github.com/engrarifse/perception-test-suite) | Automated tests for a camera object detector that finds pedestrians and vehicles. The detector is a public pretrained model (YOLOX-tiny). This project is about testing it. | no test run on GitHub |

### Test automation for machines

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/edrive-integration-bench"><img src="pictures/project-edrive-integration-bench.png" width="100%" alt="Torque, voltage and contactor when a high voltage plug opens: the torque is gone after 52 ms, the contactor opens after 68 ms, and the voltage is below 60 V after 534 ms"></a>
<h3><a href="https://github.com/engrarifse/edrive-integration-bench">E-drive integration bench</a></h3>
Integration tests for the high voltage drive of an electric car: switch on, drive, switch off safely, and use as little energy as possible. The car is virtual, the CAN messages are real bytes.<br><br>
<a href="https://github.com/engrarifse/edrive-integration-bench/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/edrive-integration-bench/actions/workflows/tests.yml/badge.svg" alt="Test run of E-drive integration bench"></a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/engrarifse/radar-test-pipeline"><img src="pictures/project-radar-test-pipeline.svg" width="100%" alt="Distance error over 14 nights: it doubles in night 6, but stays below the limit until night 12"></a>
<h3><a href="https://github.com/engrarifse/radar-test-pipeline">Radar test pipeline</a></h3>
Tests the software of a long range car radar every night. A signal generator plays echoes, the radar measures them, and a pipeline compares every value with the requirements and with the nights before. So it also finds small mistakes that no single test sees.<br><br>
<a href="https://github.com/engrarifse/radar-test-pipeline/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/radar-test-pipeline/actions/workflows/tests.yml/badge.svg" alt="Test run of Radar test pipeline"></a>
</td>
</tr>
</table>

| Project | What it does | Tests |
|---|---|---|
| [CT image pipeline load test](https://github.com/engrarifse/ct-pipeline-load-test) | A virtual CT scanner takes images of a virtual body from head to feet. Three computer nodes receive the images, check their quality and store the good ones, 1200 images in one second for each node. | <a href="https://github.com/engrarifse/ct-pipeline-load-test/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/ct-pipeline-load-test/actions/workflows/tests.yml/badge.svg" alt="Test run of CT image pipeline load test"></a> |
| [Device update test bench](https://github.com/engrarifse/device-update-test-bench) | Tests firmware updates and restarts of devices in a small network. The bench sends new firmware, cuts the power in the middle, restarts devices many times and checks if they always come back. | <a href="https://github.com/engrarifse/device-update-test-bench/actions/workflows/tests.yml"><img src="https://github.com/engrarifse/device-update-test-bench/actions/workflows/tests.yml/badge.svg" alt="Test run of Device update test bench"></a> |

The badge shows the last test run on GitHub.

## Tools in these projects

The number says in how many projects I use the tool.

| | |
|---|---|
| **AI and data** | <img src="https://img.shields.io/badge/NumPy-7-013243?logo=numpy&amp;logoColor=white" alt="NumPy: 7"> <img src="https://img.shields.io/badge/ONNX-4-005CED?logo=onnx&amp;logoColor=white" alt="ONNX: 4"> <img src="https://img.shields.io/badge/OpenCV-3-5C3EE8?logo=opencv&amp;logoColor=white" alt="OpenCV: 3"> <img src="https://img.shields.io/badge/PyTorch-3-EE4C2C?logo=pytorch&amp;logoColor=white" alt="PyTorch: 3"> <img src="https://img.shields.io/badge/MCP-1-444444" alt="MCP: 1"> <img src="https://img.shields.io/badge/MLflow-1-0194E2?logo=mlflow&amp;logoColor=white" alt="MLflow: 1"> <img src="https://img.shields.io/badge/scikit--learn-1-C96A00?logo=scikitlearn&amp;logoColor=white" alt="scikit-learn: 1"> <img src="https://img.shields.io/badge/SciPy-1-0B5394?logo=scipy&amp;logoColor=white" alt="SciPy: 1"> |
| **Testing** | <img src="https://img.shields.io/badge/pytest-10-0A9EDC?logo=pytest&amp;logoColor=white" alt="pytest: 10"> <img src="https://img.shields.io/badge/Hypothesis-4-5B4B8A" alt="Hypothesis: 4"> <img src="https://img.shields.io/badge/Playwright-2-2EAD33" alt="Playwright: 2"> <img src="https://img.shields.io/badge/DeepEval-1-6B3FA0" alt="DeepEval: 1"> <img src="https://img.shields.io/badge/Locust-1-2C7A4B" alt="Locust: 1"> <img src="https://img.shields.io/badge/Robot%20Framework-1-000000?logo=robotframework&amp;logoColor=white" alt="Robot Framework: 1"> |
| **Machines** | <img src="https://img.shields.io/badge/CAN%20bus-3-1F5F8B" alt="CAN bus: 3"> <img src="https://img.shields.io/badge/DBC%20files-2-1F5F8B" alt="DBC files: 2"> <img src="https://img.shields.io/badge/SCPI%20instruments-1-1F5F8B" alt="SCPI instruments: 1"> <img src="https://img.shields.io/badge/Serial%20port-1-1F5F8B" alt="Serial port: 1"> <img src="https://img.shields.io/badge/SNMP-1-1F5F8B" alt="SNMP: 1"> <img src="https://img.shields.io/badge/SSH-1-1F5F8B" alt="SSH: 1"> <img src="https://img.shields.io/badge/UDS%20diagnostics-1-1F5F8B" alt="UDS diagnostics: 1"> |
| **Delivery** | <img src="https://img.shields.io/badge/GitHub%20Actions-9-2088FF?logo=githubactions&amp;logoColor=white" alt="GitHub Actions: 9"> <img src="https://img.shields.io/badge/Docker-3-2496ED?logo=docker&amp;logoColor=white" alt="Docker: 3"> <img src="https://img.shields.io/badge/FastAPI-3-05857A?logo=fastapi&amp;logoColor=white" alt="FastAPI: 3"> <img src="https://img.shields.io/badge/Azure%20DevOps-2-0062AD" alt="Azure DevOps: 2"> <img src="https://img.shields.io/badge/Jenkins-2-B3382C?logo=jenkins&amp;logoColor=white" alt="Jenkins: 2"> |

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
