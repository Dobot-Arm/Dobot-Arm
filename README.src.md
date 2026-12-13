<!-- Source of README.md. Edit this file, then run: python3 scripts/build_readme.py -->

![DOBOT open source — SDKs, ROS 2 packages and research code](assets/banner.svg)

<h3 align="center">Open-source software for Dobot robots</h3>

<p align="center">
Collaborative arms · Desktop arms · Legged robots · Humanoids<br>
SDKs, ROS packages, simulation and research code
</p>

<p align="center">
<a href="README.zh-CN.md">简体中文</a> · English · <a href="#the-robots-behind-the-code">Robots</a> · <a href="#which-robot-do-you-have">Start here</a> · <a href="#repositories">Repositories</a>
</p>

<p align="center">
<img alt="Robot" src="https://img.shields.io/badge/Robot-9%20platforms-2F6BFF?style=flat-square&amp;labelColor=0B1220">
<img alt="Platform" src="https://img.shields.io/badge/Platform-ROS%201%20%C2%B7%20ROS%202-E67E22?style=flat-square&amp;labelColor=0B1220">
<img alt="Language" src="https://img.shields.io/badge/Language-Python%20%C2%B7%20C%2B%2B%20%C2%B7%20LabVIEW-2F6BFF?style=flat-square&amp;labelColor=0B1220">
<img alt="Protocol" src="https://img.shields.io/badge/Protocol-TCP%2FIP%20%C2%B7%20DDS-2EA44F?style=flat-square&amp;labelColor=0B1220">
</p>

<p align="center">
<a href="https://www.dobot-robots.com/"><img alt="dobot-robots.com" src="https://img.shields.io/badge/dobot--robots.com-0B1220?style=flat-square&amp;logo=googlechrome&amp;logoColor=white"></a>
<a href="https://www.youtube.com/@DobotRobotics"><img alt="YouTube" src="https://img.shields.io/badge/YouTube-0B1220?style=flat-square&amp;logo=youtube&amp;logoColor=white"></a>
<a href="https://x.com/DobotRobotics"><img alt="X" src="https://img.shields.io/badge/X-0B1220?style=flat-square&amp;logo=x&amp;logoColor=white"></a>
<a href="https://www.linkedin.com/company/dobotrobotics"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0B1220?style=flat-square&amp;logo=linkedin&amp;logoColor=white"></a>
</p>

## The robots behind the code

<table width="860">
  <tbody>
  <tr>
    <td width="260" align="center"><img src="assets/cr-series.png" alt="CRS series collaborative arms" width="180"><br><br><b>CRS · CRA series</b><br><sub>6-axis collaborative arms</sub></td>
    <td width="260" align="center"><img src="assets/mg400.png" alt="MG400 desktop 4-axis arm" width="180"><br><br><b>MG400</b><br><sub>Desktop 4-axis arm</sub></td>
    <td width="260" align="center"><img src="assets/magician.png" alt="Magician series education robots" width="180"><br><br><b>Magician series</b><br><sub>Desktop education robots</sub></td>
  </tr>
  </tbody>
  <tbody>
  <tr>
    <td width="260" align="center"><img src="assets/nova.png" alt="Nova 6-axis collaborative arm" width="180"><br><br><b>Nova</b><br><sub>6-axis collaborative arm</sub></td>
    <td width="260" align="center"><img src="assets/x-trainer.png" alt="X-Trainer dual-arm AI training platform" width="180"><br><br><b>X-Trainer</b><br><sub>Dual-arm AI training platform</sub></td>
    <td width="260" align="center"><img src="assets/rover-x1.png" alt="Rover X1 quadruped" width="180"><br><br><b>Rover X1</b><br><sub>Quadruped robot</sub></td>
  </tr>
  </tbody>
  <tbody>
  <tr>
    <td width="260" align="center"><img src="assets/atom-w.png" alt="ATOM-W wheeled humanoid" width="180"><br><br><b>ATOM-W</b><br><sub>Wheeled humanoid</sub></td>
    <td width="260" align="center"><img src="assets/atom.png" alt="ATOM full-size humanoid" width="180"><br><br><b>ATOM</b><br><sub>Full-size humanoid</sub></td>
    <td width="260" align="center"><img src="assets/lumo.png" alt="LUMO compact humanoid" width="180"><br><br><b>LUMO</b><br><sub>Compact humanoid</sub></td>
  </tr>
  </tbody>
</table>

## Which robot do you have?

| Robot | Interface | Start with |
|:--|:--|:--|
| MG400 · M1Pro | TCP/IP, 4-axis | [TCP-IP-4Axis-Python](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python) |
| CR series · Nova | TCP/IP, 6-axis V3 | [TCP-IP-Python-V3](https://github.com/Dobot-Arm/TCP-IP-Python-V3) |
| CRA series · E6 | TCP/IP, 6-axis V4 | [TCP-IP-Python-V4](https://github.com/Dobot-Arm/TCP-IP-Python-V4) |
| CRA · E6 · Nova | ROS 2 Humble | [DOBOT_6Axis_ROS2_V4](https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4) |
| X-Trainer | Teleop UI · Isaac Lab | [dobot_xtrainer](https://github.com/Dobot-Arm/dobot_xtrainer) · [x-trainer](https://github.com/embodied-dobot/x-trainer) |
| Magician | ROS 1 (legacy) | [Magician_ROS](https://github.com/Dobot-Arm/Magician_ROS) |
| Rover X1 | CycloneDDS · gRPC | [dobot_quad_sdk](https://github.com/Dobot-Team/dobot_quad_sdk) |
| ATOM | RPC + DDS | [dobot_atom_sdk](https://github.com/Dobot-Arm/dobot_atom_sdk) |
| LUMO | JSON-RPC + Fast DDS | [dobot-lumo-sdk-cpp](https://github.com/embodied-dobot/dobot-lumo-sdk-cpp) |

## Repositories

### 1. Collaborative and desktop arms — Dobot-Arm

#### Protocols

| Protocol | Robots | Repository |
|:--|:--|:--|
| TCP/IP, 4-axis | MG400 · M1Pro | [TCP-IP-Protocol-4AXis](https://github.com/Dobot-Arm/TCP-IP-Protocol-4AXis) |
| TCP/IP, 6-axis V3 | CR series · Nova | [TCP-IP-Protocol-6AXis-V3](https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V3) |
| TCP/IP, 6-axis V4 | CRA series · E6 | [TCP-IP-Protocol-6AXis-V4](https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V4) |

#### SDKs by language

| Language    | 4-axis MG400 · M1Pro                                                      | 6-axis V3 CR · Nova                                                 | 6-axis V4 CRA · E6                                                                    |
| :---------- | :------------------------------------------------------------------------ | :------------------------------------------------------------------ | :------------------------------------------------------------------------------------ |
| **Python**  | [TCP-IP-4Axis-Python](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python)   | [TCP-IP-Python-V3](https://github.com/Dobot-Arm/TCP-IP-Python-V3)   | [TCP-IP-Python-V4](https://github.com/Dobot-Arm/TCP-IP-Python-V4)                     |
| **C++**     | [TCP-IP-4Axis-CPP](https://github.com/Dobot-Arm/TCP-IP-4Axis-CPP)         | [TCP-IP-CR-CPP-V3](https://github.com/Dobot-Arm/TCP-IP-CR-CPP-V3)   | [TCP-IP-CR-CPP-V4](https://github.com/Dobot-Arm/TCP-IP-CR-CPP-V4)                     |
| **C#**      | [TCP-IP-4Axis-CSharp](https://github.com/Dobot-Arm/TCP-IP-4Axis-CSharp)   | [TCP-IP-V3-CSharp](https://github.com/Dobot-Arm/TCP-IP-V3-CSharp)   | [TCP-IP-V4-CSharp](https://github.com/Dobot-Arm/TCP-IP-V4-CSharp)                     |
| **Java**    | [TCP-IP-4Axis-Java](https://github.com/Dobot-Arm/TCP-IP-4Axis-Java)       | [TCP-IP-CR-Java](https://github.com/Dobot-Arm/TCP-IP-CR-Java)       | [TCP-IP-CRA-E6-Java-main](https://github.com/Dobot-Arm/TCP-IP-CRA-E6-Java-main)       |
| **MATLAB**  | [TCP-IP-4Axis-MATLAB](https://github.com/Dobot-Arm/TCP-IP-4Axis-MATLAB)   | [TCP-IP-CR-MATLAB](https://github.com/Dobot-Arm/TCP-IP-CR-MATLAB)   | [TCP-IP-V4-MATLAB](https://github.com/Dobot-Arm/TCP-IP-V4-MATLAB)                     |
| **LabVIEW** | [TCP-IP-4Axis-LabVIEW](https://github.com/Dobot-Arm/TCP-IP-4Axis-LabVIEW) | [TCP-IP-CR-LabVIEW](https://github.com/Dobot-Arm/TCP-IP-CR-LabVIEW) | [TCP-IP-CRA-E6-LabVIEW-main](https://github.com/Dobot-Arm/TCP-IP-CRA-E6-LabVIEW-main) |
| **Android** | [TCP-IP-4Axis-Android](https://github.com/Dobot-Arm/TCP-IP-4Axis-Android) | [TCP-IP-CR-Android](https://github.com/Dobot-Arm/TCP-IP-CR-Android) | —                                                                                     |

#### ROS and ROS 2

| Package | Robots | Stack |
|:--|:--|:--|
| [DOBOT_6Axis_ROS2_V4](https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4) | CRA · E6 · Nova | ROS 2 Humble · MoveIt · Gazebo |
| [DOBOT_6Axis_ROS2_V3](https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V3) | CR · Nova | ROS 2 |
| [TCP-IP-ROS-6AXis](https://github.com/Dobot-Arm/TCP-IP-ROS-6AXis) | CR · CRA · E6 · Nova | ROS 1 Kinetic / Melodic / Noetic |
| [MG400_ROS](https://github.com/Dobot-Arm/MG400_ROS) | MG400 | ROS 1 |
| [M1Pro-ROS](https://github.com/Dobot-Arm/M1Pro-ROS) | M1Pro | ROS 1 |
| [Magician_ROS](https://github.com/Dobot-Arm/Magician_ROS) | Magician | ROS 1 |

#### Tools and samples

| Repository | What it does |
|:--|:--|
| [DobotLink](https://github.com/Dobot-Arm/DobotLink) | Host-side communication toolkit, with a LabVIEW binding |
| [DobotLink-LabVIEW](https://github.com/Dobot-Arm/DobotLink-LabVIEW) | LabVIEW driver for DobotLink |
| [DebugTools](https://github.com/Dobot-Arm/DebugTools) | Qt plugin for DobotSCStudio communication debugging |
| [DobotVisionStudio_QtModule](https://github.com/Dobot-Arm/DobotVisionStudio_QtModule) | Qt modules that bridge Dobot robots and Hikrobot vision |
| [DobotCameraCalibrate](https://github.com/Dobot-Arm/DobotCameraCalibrate) | Camera calibration tool |
| [DRobotMaintenanceTool](https://github.com/Dobot-Arm/DRobotMaintenanceTool) | Robot maintenance utility |

#### Application demos

| Repository | What it does |
|:--|:--|
| [Dobot_CRtrainer](https://github.com/Dobot-Edu/Dobot_CRtrainer) | CR5A teleoperation with a leader arm or Quest 3, dual RealSense, LeRobot data and π0.5 training |
| [Dobot_CRtrainer_Sim](https://github.com/Dobot-Edu/Dobot_CRtrainer_Sim) | Isaac Sim orange picking with CR5A + AG95 and ACT training |
| [Dobot_Nova_Mobile](https://github.com/Dobot-Edu/Dobot_Nova_Mobile) | Nova mobile manipulation with Quest VR teleoperation, 25 Hz capture, LeRobot v3 and π0.5 |

### 2. dual-arm AI training platform — X-Trainer

| Repository | What it does |
|:--|:--|
| [x-trainer](https://github.com/embodied-dobot/x-trainer) | Isaac Lab pipeline for the X-Trainer dual-arm robot: simulation, keyboard and leader teleoperation, 30 Hz data capture for LeRobot |
| [dobot_xtrainer](https://github.com/Dobot-Arm/dobot_xtrainer) | X-Trainer operation and control interface for teleoperation and data processing (GPL-3.0) |
| [X-Trainer-Pi0.5-JAX](https://github.com/Dobot-Edu/X-Trainer-Pi0.5-JAX) | End-to-end π0.5 (JAX / OpenPI): data, LeRobot conversion, fine-tuning or LoRA, policy server and real-robot inference |
| [X-Trainer-Data-Teleoperation-UI](https://github.com/Dobot-Edu/X-Trainer-Data-Teleoperation-UI) | Web console for dual-arm teleoperation, recording, camera preview and Diffusion Policy inference |
| [X-trainer-tube](https://github.com/Dobot-Edu/X-trainer-tube) | Tube-insertion task in Isaac Sim / Isaac Lab, with a dataset and pretrained-policy evaluation |
| [xtrainer-six-scenes](https://github.com/Dobot-Edu/xtrainer-six-scenes) | Six Isaac Sim scenes and the vendor USD assets, shipped as a split archive |

### 3. Legged robots — Rover X1-EDU

| Repository | What it does |
|:--|:--|
| [dobot_quad_sdk](https://github.com/Dobot-Team/dobot_quad_sdk) | Rover X1 development kit: CycloneDDS for low-level control, gRPC for the high-level API, C++ and Python |
| [dobot_rover_simulation](https://github.com/Dobot-Team/dobot_rover_simulation) | RL training (legged_gym on Isaac Gym) and sim2real deployment for the quadruped |
| [dobot_track](https://github.com/Dobot-Team/dobot_track) | DobotTrack: target-grounded VLA for quadruped person following — training, Habitat evaluation, weights ([project page](https://dobot-team.github.io/dobottrack-web/) · [arXiv](https://arxiv.org/abs/2611.09041)) |
| [dobot_roam](https://github.com/Dobot-Team/dobot_roam) | DobotRoam: roaming and motion-intent navigation from one shared VLA policy ([project page](https://dobot-team.github.io/dobotroam-web/)) |
| [dobot_ethernet_master_sdk](https://github.com/Dobot-Team/dobot_ethernet_master_sdk) | Ethernet/UDP real-time servo SDK — up to 30 motors at a 1 ms cycle (proprietary license) |
| [dobot_quad_integrated](https://github.com/Dobot-Edu/dobot_quad_integrated) | Rover X1 demo: voice control, depth avoidance, IMU balance and RViz in one ROS 2 stack |
| [dobot_quad_voice_control](https://github.com/Dobot-Edu/dobot_quad_voice_control) | Rover X1 demo: voice commands through Baidu ASR, executed via the Dobot SDK |
| [dobot_quad_balance_control](https://github.com/Dobot-Edu/dobot_quad_balance_control) | Rover X1 demo: roll and pitch balance compensation from low-level IMU state |
| [dobot_quad_safety_guard](https://github.com/Dobot-Edu/dobot_quad_safety_guard) | Rover X1 demo: bidirectional obstacle avoidance with front and rear depth cameras |

### 4. Humanoids — ATOM, ATOM-W and LUMO

#### ATOM

| Repository | What it does |
|:--|:--|
| [dobot_atom_sdk](https://github.com/Dobot-Arm/dobot_atom_sdk) | High-level RPC and low-level DDS control, joint recording and joystick samples |
| [dobot_atom_ros2](https://github.com/Dobot-Arm/dobot_atom_ros2) | ROS 2 packages for ATOM |
| [dobot_atom_urdf](https://github.com/Dobot-Arm/dobot_atom_urdf) | ATOM URDF model |
| [Atom-Pi0.5-JAX](https://github.com/Dobot-Edu/Atom-Pi0.5-JAX) | π0.5 (JAX / OpenPI) pipeline for ATOM: data conversion, fine-tuning, serving and real-robot inference |
| [atom-locomotion-training](https://github.com/embodied-dobot/atom-locomotion-training) | Locomotion RL on Isaac Gym with a MuJoCo sim2sim stage |
| [atom-locomotion-deploy](https://github.com/embodied-dobot/atom-locomotion-deploy) | Runtime for RL policies on ATOM: 500 Hz control loop, 100 Hz ONNX inference |

#### ATOM-W

| Repository | What it does |
|:--|:--|
| [shangchao-ATOM](https://github.com/Dobot-Edu/shangchao-ATOM) | Supermarket picking with YOLO detection over DDS |
| [light_detect-ATOMW](https://github.com/Dobot-Edu/light_detect-ATOMW) | Indicator inspection with fixed and wrist RealSense cameras, OCR and button pressing |
| [LightDetect-ATOM](https://github.com/Dobot-Edu/LightDetect-ATOM) | Light recognition with YOLO11, navigation and switch operation |

#### LUMO

| Repository | What it does |
|:--|:--|
| [dobot-lumo-sdk-cpp](https://github.com/embodied-dobot/dobot-lumo-sdk-cpp) | C++ SDK over JSON-RPC and Fast DDS, prebuilt for x86_64 and aarch64 |
| [dobot-lumo-sdk-py](https://github.com/embodied-dobot/dobot-lumo-sdk-py) | Python wrapper (pybind11) for Python 3.12 |
| [dobot-lumo-sdk-ros2](https://github.com/embodied-dobot/dobot-lumo-sdk-ros2) | ROS 2 interface package with C++/Python clients and Docker images |
| [lumo_rl_lab](https://github.com/embodied-dobot/lumo_rl_lab) | Velocity-tracking RL for LUMO P2 on Isaac Lab and RSL-RL |
| [lumo_rl_mjlab](https://github.com/embodied-dobot/lumo_rl_mjlab) | Flat-ground velocity-tracking example on mjlab (MuJoCo) |
| [lumo_rl_deploy](https://github.com/embodied-dobot/lumo_rl_deploy) | sim2sim and sim2real deployment for the LUMO policies |

### Data, vision and embodied AI

| Repository | What it does |
|:--|:--|
| [Embodylink](https://github.com/Dobot-Arm/Embodylink) | Toolkit for robot data collection, annotation and model training |
| [DOBOT-ARISE](https://github.com/embodied-dobot/DOBOT-ARISE) | Research code for ARISE: a frozen VLA plus a learned residual policy ([arXiv 2612.05720](https://arxiv.org/abs/2612.05720)) |
| [dobot_ros2_vision](https://github.com/Dobot-Arm/dobot_ros2_vision) | ROS 2 vision package for the EG0053-01 workstation |
| [voice_txt_command](https://github.com/Dobot-Arm/voice_txt_command) | End-to-end voice → text → robot command pipeline |

## Community

- **Bugs and questions** — open an issue in the repository you are using. Include your robot model, controller version and the steps that failed.
- **Product information** — [dobot-robots.com](https://www.dobot-robots.com/), including the [ATOM](https://www.dobot-robots.com/products/humanoid-robots/atom.html), [LUMO](https://www.dobot-robots.com/products/humanoid-robots/lumo.html), [MG400](https://www.dobot-robots.com/products/desktop-four-axis/mg400.html), [CRA](https://www.dobot-robots.com/products/cra-series/dobot-cra-series.html), [Nova](https://www.dobot-robots.com/products/nova-series/dobot-nova-series.html) and [Magician](https://www.dobot-robots.com/products/education/magician.html) pages.
- **Commercial support** — [contact Dobot](https://www.dobot-robots.com/about/contact-us).
- Dobot's public code spans four GitHub accounts.

| Account                                             | What lives there                                                      |
| --------------------------------------------------- | --------------------------------------------------------------------- |
| [Dobot-Arm](https://github.com/Dobot-Arm)           | Collaborative and desktop arms, ATOM, protocol docs and tools         |
| [Dobot-Edu](https://github.com/Dobot-Edu)           | Teaching projects, VLA and teleoperation pipelines, application demos |
| [Dobot-Team](https://github.com/Dobot-Team)         | Rover X1 robot, plus DobotTrack and DobotRoam research                |
| [embodied-dobot](https://github.com/embodied-dobot) | LUMO humanoid, ATOM locomotion RL, teleoperation and data tools       |

Licenses vary per repository: most are MIT or Apache-2.0, many education demos have no license file yet, and one is proprietary — check the `LICENSE` before reusing code. DOBOT is a registered trademark of Dobot Robotics. Code in these repositories is provided as-is under each repository's license.
