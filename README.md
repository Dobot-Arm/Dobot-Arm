<!-- Generated from README.src.md by scripts/build_readme.py. Edit the source file instead. -->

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

<table>
  <thead>
  <tr>
    <th align="left" width="190">Robot</th>
    <th align="left" width="200">Interface</th>
    <th align="left" width="456">Start with</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="190">MG400 · M1Pro</td>
    <td align="left" width="200">TCP/IP, 4-axis</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-Python">TCP-IP-4Axis-Python</a></td>
  </tr>
  <tr>
    <td align="left" width="190">CR series · Nova</td>
    <td align="left" width="200">TCP/IP, 6-axis V3</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/TCP-IP-Python-V3">TCP-IP-Python-V3</a></td>
  </tr>
  <tr>
    <td align="left" width="190">CRA series · E6</td>
    <td align="left" width="200">TCP/IP, 6-axis V4</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/TCP-IP-Python-V4">TCP-IP-Python-V4</a></td>
  </tr>
  <tr>
    <td align="left" width="190">CRA · E6 · Nova</td>
    <td align="left" width="200">ROS 2 Humble</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4">DOBOT_6Axis_ROS2_V4</a></td>
  </tr>
  <tr>
    <td align="left" width="190">X-Trainer</td>
    <td align="left" width="200">Teleop UI · Isaac Lab</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/dobot_xtrainer">dobot_xtrainer</a> · <a href="https://github.com/embodied-dobot/x-trainer">x-trainer</a></td>
  </tr>
  <tr>
    <td align="left" width="190">Magician</td>
    <td align="left" width="200">ROS 1 (legacy)</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/Magician_ROS">Magician_ROS</a></td>
  </tr>
  <tr>
    <td align="left" width="190">Rover X1</td>
    <td align="left" width="200">CycloneDDS · gRPC</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Team/dobot_quad_sdk">dobot_quad_sdk</a></td>
  </tr>
  <tr>
    <td align="left" width="190">ATOM</td>
    <td align="left" width="200">RPC + DDS</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/dobot_atom_sdk">dobot_atom_sdk</a></td>
  </tr>
  <tr>
    <td align="left" width="190">LUMO</td>
    <td align="left" width="200">JSON-RPC + Fast DDS</td>
    <td align="left" width="456"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-cpp">dobot-lumo-sdk-cpp</a></td>
  </tr>
  </tbody>
</table>

## Repositories

### 1. Collaborative and desktop arms — Dobot-Arm

#### Protocols

<table>
  <thead>
  <tr>
    <th align="left" width="190">Protocol</th>
    <th align="left" width="180">Robots</th>
    <th align="left" width="476">Repository</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="190">TCP/IP, 4-axis</td>
    <td align="left" width="180">MG400 · M1Pro</td>
    <td align="left" width="476"><a href="https://github.com/Dobot-Arm/TCP-IP-Protocol-4AXis">TCP-IP-Protocol-4AXis</a></td>
  </tr>
  <tr>
    <td align="left" width="190">TCP/IP, 6-axis V3</td>
    <td align="left" width="180">CR series · Nova</td>
    <td align="left" width="476"><a href="https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V3">TCP-IP-Protocol-6AXis-V3</a></td>
  </tr>
  <tr>
    <td align="left" width="190">TCP/IP, 6-axis V4</td>
    <td align="left" width="180">CRA series · E6</td>
    <td align="left" width="476"><a href="https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V4">TCP-IP-Protocol-6AXis-V4</a></td>
  </tr>
  </tbody>
</table>

#### SDKs by language

<table>
  <thead>
  <tr>
    <th align="left" width="100">Language</th>
    <th align="left" width="260">4-axis MG400 · M1Pro</th>
    <th align="left" width="210">6-axis V3 CR · Nova</th>
    <th align="left" width="276">6-axis V4 CRA · E6</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="100"><b>Python</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-Python">TCP-IP-4Axis-Python</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-Python-V3">TCP-IP-Python-V3</a></td>
    <td align="left" width="276"><a href="https://github.com/Dobot-Arm/TCP-IP-Python-V4">TCP-IP-Python-V4</a></td>
  </tr>
  <tr>
    <td align="left" width="100"><b>C++</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-CPP">TCP-IP-4Axis-CPP</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-CR-CPP-V3">TCP-IP-CR-CPP-V3</a></td>
    <td align="left" width="276"><a href="https://github.com/Dobot-Arm/TCP-IP-CR-CPP-V4">TCP-IP-CR-CPP-V4</a></td>
  </tr>
  <tr>
    <td align="left" width="100"><b>C#</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-CSharp">TCP-IP-4Axis-CSharp</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-V3-CSharp">TCP-IP-V3-CSharp</a></td>
    <td align="left" width="276"><a href="https://github.com/Dobot-Arm/TCP-IP-V4-CSharp">TCP-IP-V4-CSharp</a></td>
  </tr>
  <tr>
    <td align="left" width="100"><b>Java</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-Java">TCP-IP-4Axis-Java</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-CR-Java">TCP-IP-CR-Java</a></td>
    <td align="left" width="276"><a href="https://github.com/Dobot-Arm/TCP-IP-CRA-E6-Java-main">TCP-IP-CRA-E6-Java-main</a></td>
  </tr>
  <tr>
    <td align="left" width="100"><b>MATLAB</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-MATLAB">TCP-IP-4Axis-MATLAB</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-CR-MATLAB">TCP-IP-CR-MATLAB</a></td>
    <td align="left" width="276"><a href="https://github.com/Dobot-Arm/TCP-IP-V4-MATLAB">TCP-IP-V4-MATLAB</a></td>
  </tr>
  <tr>
    <td align="left" width="100"><b>LabVIEW</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-LabVIEW">TCP-IP-4Axis-LabVIEW</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-CR-LabVIEW">TCP-IP-CR-LabVIEW</a></td>
    <td align="left" width="276"><a href="https://github.com/Dobot-Arm/TCP-IP-CRA-E6-LabVIEW-main">TCP-IP-CRA-E6-LabVIEW-main</a></td>
  </tr>
  <tr>
    <td align="left" width="100"><b>Android</b></td>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-Android">TCP-IP-4Axis-Android</a></td>
    <td align="left" width="210"><a href="https://github.com/Dobot-Arm/TCP-IP-CR-Android">TCP-IP-CR-Android</a></td>
    <td align="left" width="276">—</td>
  </tr>
  </tbody>
</table>

#### ROS and ROS 2

<table>
  <thead>
  <tr>
    <th align="left" width="260">Package</th>
    <th align="left" width="200">Robots</th>
    <th align="left" width="386">Stack</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4">DOBOT_6Axis_ROS2_V4</a></td>
    <td align="left" width="200">CRA · E6 · Nova</td>
    <td align="left" width="386">ROS 2 Humble · MoveIt · Gazebo</td>
  </tr>
  <tr>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V3">DOBOT_6Axis_ROS2_V3</a></td>
    <td align="left" width="200">CR · Nova</td>
    <td align="left" width="386">ROS 2</td>
  </tr>
  <tr>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/TCP-IP-ROS-6AXis">TCP-IP-ROS-6AXis</a></td>
    <td align="left" width="200">CR · CRA · E6 · Nova</td>
    <td align="left" width="386">ROS 1 Kinetic / Melodic / Noetic</td>
  </tr>
  <tr>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/MG400_ROS">MG400_ROS</a></td>
    <td align="left" width="200">MG400</td>
    <td align="left" width="386">ROS 1</td>
  </tr>
  <tr>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/M1Pro-ROS">M1Pro-ROS</a></td>
    <td align="left" width="200">M1Pro</td>
    <td align="left" width="386">ROS 1</td>
  </tr>
  <tr>
    <td align="left" width="260"><a href="https://github.com/Dobot-Arm/Magician_ROS">Magician_ROS</a></td>
    <td align="left" width="200">Magician</td>
    <td align="left" width="386">ROS 1</td>
  </tr>
  </tbody>
</table>

#### Tools and samples

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotLink">DobotLink</a></td>
    <td align="left" width="486">Host-side communication toolkit, with a LabVIEW binding</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotLink-LabVIEW">DobotLink-LabVIEW</a></td>
    <td align="left" width="486">LabVIEW driver for DobotLink</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DebugTools">DebugTools</a></td>
    <td align="left" width="486">Qt plugin for DobotSCStudio communication debugging</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotVisionStudio_QtModule">DobotVisionStudio_QtModule</a></td>
    <td align="left" width="486">Qt modules that bridge Dobot robots and Hikrobot vision</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotCameraCalibrate">DobotCameraCalibrate</a></td>
    <td align="left" width="486">Camera calibration tool</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DRobotMaintenanceTool">DRobotMaintenanceTool</a></td>
    <td align="left" width="486">Robot maintenance utility</td>
  </tr>
  </tbody>
</table>

#### Application demos

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Dobot_CRtrainer">Dobot_CRtrainer</a></td>
    <td align="left" width="486">CR5A teleoperation with a leader arm or Quest 3, dual RealSense, LeRobot data and π0.5 training</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Dobot_CRtrainer_Sim">Dobot_CRtrainer_Sim</a></td>
    <td align="left" width="486">Isaac Sim orange picking with CR5A + AG95 and ACT training</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Dobot_Nova_Mobile">Dobot_Nova_Mobile</a></td>
    <td align="left" width="486">Nova mobile manipulation with Quest VR teleoperation, 25 Hz capture, LeRobot v3 and π0.5</td>
  </tr>
  </tbody>
</table>

### 2. dual-arm AI training platform — X-Trainer

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/x-trainer">x-trainer</a></td>
    <td align="left" width="486">Isaac Lab pipeline for the X-Trainer dual-arm robot: simulation, keyboard and leader teleoperation, 30 Hz data capture for LeRobot</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_xtrainer">dobot_xtrainer</a></td>
    <td align="left" width="486">X-Trainer operation and control interface for teleoperation and data processing (GPL-3.0)</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/X-Trainer-Pi0.5-JAX">X-Trainer-Pi0.5-JAX</a></td>
    <td align="left" width="486">End-to-end π0.5 (JAX / OpenPI): data, LeRobot conversion, fine-tuning or LoRA, policy server and real-robot inference</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/X-Trainer-Data-Teleoperation-UI">X-Trainer-Data-Teleoperation-UI</a></td>
    <td align="left" width="486">Web console for dual-arm teleoperation, recording, camera preview and Diffusion Policy inference</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/X-trainer-tube">X-trainer-tube</a></td>
    <td align="left" width="486">Tube-insertion task in Isaac Sim / Isaac Lab, with a dataset and pretrained-policy evaluation</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/xtrainer-six-scenes">xtrainer-six-scenes</a></td>
    <td align="left" width="486">Six Isaac Sim scenes and the vendor USD assets, shipped as a split archive</td>
  </tr>
  </tbody>
</table>

### 3. Legged robots — Rover X1-EDU

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_quad_sdk">dobot_quad_sdk</a></td>
    <td align="left" width="486">Rover X1 development kit: CycloneDDS for low-level control, gRPC for the high-level API, C++ and Python</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_rover_simulation">dobot_rover_simulation</a></td>
    <td align="left" width="486">RL training (legged_gym on Isaac Gym) and sim2real deployment for the quadruped</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_track">dobot_track</a></td>
    <td align="left" width="486">DobotTrack: target-grounded VLA for quadruped person following — training, Habitat evaluation, weights (<a href="https://dobot-team.github.io/dobottrack-web/">project page</a> · <a href="https://arxiv.org/abs/2611.09041">arXiv</a>)</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_roam">dobot_roam</a></td>
    <td align="left" width="486">DobotRoam: roaming and motion-intent navigation from one shared VLA policy (<a href="https://dobot-team.github.io/dobotroam-web/">project page</a>)</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_ethernet_master_sdk">dobot_ethernet_master_sdk</a></td>
    <td align="left" width="486">Ethernet/UDP real-time servo SDK — up to 30 motors at a 1 ms cycle (proprietary license)</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_integrated">dobot_quad_integrated</a></td>
    <td align="left" width="486">Rover X1 demo: voice control, depth avoidance, IMU balance and RViz in one ROS 2 stack</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_voice_control">dobot_quad_voice_control</a></td>
    <td align="left" width="486">Rover X1 demo: voice commands through Baidu ASR, executed via the Dobot SDK</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_balance_control">dobot_quad_balance_control</a></td>
    <td align="left" width="486">Rover X1 demo: roll and pitch balance compensation from low-level IMU state</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_safety_guard">dobot_quad_safety_guard</a></td>
    <td align="left" width="486">Rover X1 demo: bidirectional obstacle avoidance with front and rear depth cameras</td>
  </tr>
  </tbody>
</table>

### 4. Humanoids — ATOM, ATOM-W and LUMO

#### ATOM

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_atom_sdk">dobot_atom_sdk</a></td>
    <td align="left" width="486">High-level RPC and low-level DDS control, joint recording and joystick samples</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_atom_ros2">dobot_atom_ros2</a></td>
    <td align="left" width="486">ROS 2 packages for ATOM</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_atom_urdf">dobot_atom_urdf</a></td>
    <td align="left" width="486">ATOM URDF model</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Atom-Pi0.5-JAX">Atom-Pi0.5-JAX</a></td>
    <td align="left" width="486">π0.5 (JAX / OpenPI) pipeline for ATOM: data conversion, fine-tuning, serving and real-robot inference</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/atom-locomotion-training">atom-locomotion-training</a></td>
    <td align="left" width="486">Locomotion RL on Isaac Gym with a MuJoCo sim2sim stage</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/atom-locomotion-deploy">atom-locomotion-deploy</a></td>
    <td align="left" width="486">Runtime for RL policies on ATOM: 500 Hz control loop, 100 Hz ONNX inference</td>
  </tr>
  </tbody>
</table>

#### ATOM-W

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/shangchao-ATOM">shangchao-ATOM</a></td>
    <td align="left" width="486">Supermarket picking with YOLO detection over DDS</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/light_detect-ATOMW">light_detect-ATOMW</a></td>
    <td align="left" width="486">Indicator inspection with fixed and wrist RealSense cameras, OCR and button pressing</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/LightDetect-ATOM">LightDetect-ATOM</a></td>
    <td align="left" width="486">Light recognition with YOLO11, navigation and switch operation</td>
  </tr>
  </tbody>
</table>

#### LUMO

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-cpp">dobot-lumo-sdk-cpp</a></td>
    <td align="left" width="486">C++ SDK over JSON-RPC and Fast DDS, prebuilt for x86_64 and aarch64</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-py">dobot-lumo-sdk-py</a></td>
    <td align="left" width="486">Python wrapper (pybind11) for Python 3.12</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-ros2">dobot-lumo-sdk-ros2</a></td>
    <td align="left" width="486">ROS 2 interface package with C++/Python clients and Docker images</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/lumo_rl_lab">lumo_rl_lab</a></td>
    <td align="left" width="486">Velocity-tracking RL for LUMO P2 on Isaac Lab and RSL-RL</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/lumo_rl_mjlab">lumo_rl_mjlab</a></td>
    <td align="left" width="486">Flat-ground velocity-tracking example on mjlab (MuJoCo)</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/lumo_rl_deploy">lumo_rl_deploy</a></td>
    <td align="left" width="486">sim2sim and sim2real deployment for the LUMO policies</td>
  </tr>
  </tbody>
</table>

### Data, vision and embodied AI

<table>
  <thead>
  <tr>
    <th align="left" width="360">Repository</th>
    <th align="left" width="486">What it does</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/Embodylink">Embodylink</a></td>
    <td align="left" width="486">Toolkit for robot data collection, annotation and model training</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/DOBOT-ARISE">DOBOT-ARISE</a></td>
    <td align="left" width="486">Research code for ARISE: a frozen VLA plus a learned residual policy (<a href="https://arxiv.org/abs/2612.05720">arXiv 2612.05720</a>)</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_ros2_vision">dobot_ros2_vision</a></td>
    <td align="left" width="486">ROS 2 vision package for the EG0053-01 workstation</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/voice_txt_command">voice_txt_command</a></td>
    <td align="left" width="486">End-to-end voice → text → robot command pipeline</td>
  </tr>
  </tbody>
</table>

## Community

- **Bugs and questions** — open an issue in the repository you are using. Include your robot model, controller version and the steps that failed.
- **Product information** — [dobot-robots.com](https://www.dobot-robots.com/), including the [ATOM](https://www.dobot-robots.com/products/humanoid-robots/atom.html), [LUMO](https://www.dobot-robots.com/products/humanoid-robots/lumo.html), [MG400](https://www.dobot-robots.com/products/desktop-four-axis/mg400.html), [CRA](https://www.dobot-robots.com/products/cra-series/dobot-cra-series.html), [Nova](https://www.dobot-robots.com/products/nova-series/dobot-nova-series.html) and [Magician](https://www.dobot-robots.com/products/education/magician.html) pages.
- **Commercial support** — [contact Dobot](https://www.dobot-robots.com/about/contact-us).
- Dobot's public code spans four GitHub accounts.

<table>
  <thead>
  <tr>
    <th align="left" width="220">Account</th>
    <th align="left" width="626">What lives there</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="220"><a href="https://github.com/Dobot-Arm">Dobot-Arm</a></td>
    <td align="left" width="626">Collaborative and desktop arms, ATOM, protocol docs and tools</td>
  </tr>
  <tr>
    <td align="left" width="220"><a href="https://github.com/Dobot-Edu">Dobot-Edu</a></td>
    <td align="left" width="626">Teaching projects, VLA and teleoperation pipelines, application demos</td>
  </tr>
  <tr>
    <td align="left" width="220"><a href="https://github.com/Dobot-Team">Dobot-Team</a></td>
    <td align="left" width="626">Rover X1 robot, plus DobotTrack and DobotRoam research</td>
  </tr>
  <tr>
    <td align="left" width="220"><a href="https://github.com/embodied-dobot">embodied-dobot</a></td>
    <td align="left" width="626">LUMO humanoid, ATOM locomotion RL, teleoperation and data tools</td>
  </tr>
  </tbody>
</table>

Licenses vary per repository: most are MIT or Apache-2.0, many education demos have no license file yet, and one is proprietary — check the `LICENSE` before reusing code. DOBOT is a registered trademark of Dobot Robotics. Code in these repositories is provided as-is under each repository's license.
