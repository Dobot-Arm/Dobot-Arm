<!-- Generated from README.zh-CN.src.md by scripts/build_readme.py. Edit the source file instead. -->

![DOBOT 开源：SDK、ROS 2 包与研究代码](assets/banner.svg)

<h3 align="center">Dobot 机器人开源软件</h3>

<p align="center">
协作机械臂 · 桌面机械臂 · 足式机器人 · 人形机器人<br>
SDK、ROS 包、仿真与研究代码
</p>

<p align="center">
简体中文 · <a href="README.md">English</a> · <a href="#代码背后的机器人">机器人</a> · <a href="#我该从哪个仓库开始">选型</a> · <a href="#仓库一览">仓库一览</a>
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

## 代码背后的机器人

<table width="860">
  <tbody>
  <tr>
    <td width="260" align="center"><img src="assets/cr-series.png" alt="CRS 系列协作机械臂" width="180"><br><br><b>CRS · CRA 系列</b><br><sub>六轴协作机械臂</sub></td>
    <td width="260" align="center"><img src="assets/mg400.png" alt="MG400 桌面四轴机械臂" width="180"><br><br><b>MG400</b><br><sub>桌面四轴机械臂</sub></td>
    <td width="260" align="center"><img src="assets/magician.png" alt="Magician 系列教育机器人" width="180"><br><br><b>Magician 系列</b><br><sub>桌面教育机器人</sub></td>
  </tr>
  </tbody>
  <tbody>
  <tr>
    <td width="260" align="center"><img src="assets/nova.png" alt="Nova 六轴协作机械臂" width="180"><br><br><b>Nova</b><br><sub>六轴协作机械臂</sub></td>
    <td width="260" align="center"><img src="assets/x-trainer.png" alt="X-Trainer 双臂 AI 训练平台" width="180"><br><br><b>X-Trainer</b><br><sub>双臂 AI 训练平台</sub></td>
    <td width="260" align="center"><img src="assets/rover-x1.png" alt="Rover X1 四足机器人" width="180"><br><br><b>Rover X1</b><br><sub>四足机器人</sub></td>
  </tr>
  </tbody>
  <tbody>
  <tr>
    <td width="260" align="center"><img src="assets/atom-w.png" alt="ATOM-W 轮式人形机器人" width="180"><br><br><b>ATOM-W</b><br><sub>轮式人形机器人</sub></td>
    <td width="260" align="center"><img src="assets/atom.png" alt="ATOM 全尺寸人形机器人" width="180"><br><br><b>ATOM</b><br><sub>全尺寸人形机器人</sub></td>
    <td width="260" align="center"><img src="assets/lumo.png" alt="LUMO 小型人形机器人" width="180"><br><br><b>LUMO</b><br><sub>小型人形机器人</sub></td>
  </tr>
  </tbody>
</table>

## 我该从哪个仓库开始

<table>
  <thead>
  <tr>
    <th align="left" width="190">你的机器人</th>
    <th align="left" width="200">接口</th>
    <th align="left" width="456">从这里开始</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="190">MG400 · M1Pro</td>
    <td align="left" width="200">TCP/IP 四轴</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/TCP-IP-4Axis-Python">TCP-IP-4Axis-Python</a></td>
  </tr>
  <tr>
    <td align="left" width="190">CR 系列 · Nova</td>
    <td align="left" width="200">TCP/IP 六轴 V3</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/TCP-IP-Python-V3">TCP-IP-Python-V3</a></td>
  </tr>
  <tr>
    <td align="left" width="190">CRA 系列 · E6</td>
    <td align="left" width="200">TCP/IP 六轴 V4</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/TCP-IP-Python-V4">TCP-IP-Python-V4</a></td>
  </tr>
  <tr>
    <td align="left" width="190">CRA · E6 · Nova</td>
    <td align="left" width="200">ROS 2 Humble</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4">DOBOT_6Axis_ROS2_V4</a></td>
  </tr>
  <tr>
    <td align="left" width="190">X-Trainer</td>
    <td align="left" width="200">遥操作界面 · Isaac Lab</td>
    <td align="left" width="456"><a href="https://github.com/Dobot-Arm/dobot_xtrainer">dobot_xtrainer</a> · <a href="https://github.com/embodied-dobot/x-trainer">x-trainer</a></td>
  </tr>
  <tr>
    <td align="left" width="190">Magician</td>
    <td align="left" width="200">ROS 1（老款）</td>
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

## 仓库一览

### 1. 协作与桌面机械臂 · Dobot-Arm

#### 通信协议

<table>
  <thead>
  <tr>
    <th align="left" width="190">协议</th>
    <th align="left" width="180">适用机型</th>
    <th align="left" width="476">仓库</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="190">TCP/IP 四轴</td>
    <td align="left" width="180">MG400 · M1Pro</td>
    <td align="left" width="476"><a href="https://github.com/Dobot-Arm/TCP-IP-Protocol-4AXis">TCP-IP-Protocol-4AXis</a></td>
  </tr>
  <tr>
    <td align="left" width="190">TCP/IP 六轴 V3</td>
    <td align="left" width="180">CR 系列 · Nova</td>
    <td align="left" width="476"><a href="https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V3">TCP-IP-Protocol-6AXis-V3</a></td>
  </tr>
  <tr>
    <td align="left" width="190">TCP/IP 六轴 V4</td>
    <td align="left" width="180">CRA 系列 · E6</td>
    <td align="left" width="476"><a href="https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V4">TCP-IP-Protocol-6AXis-V4</a></td>
  </tr>
  </tbody>
</table>

#### 各语言 SDK

<table>
  <thead>
  <tr>
    <th align="left" width="100">语言</th>
    <th align="left" width="260">四轴 MG400 · M1Pro</th>
    <th align="left" width="210">六轴 V3 CR · Nova</th>
    <th align="left" width="276">六轴 V4 CRA · E6</th>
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

#### ROS 与 ROS 2

<table>
  <thead>
  <tr>
    <th align="left" width="260">包</th>
    <th align="left" width="200">适用机型</th>
    <th align="left" width="386">版本</th>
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

#### 工具与示例

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotLink">DobotLink</a></td>
    <td align="left" width="486">上位机通信工具包，提供 LabVIEW 绑定</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotLink-LabVIEW">DobotLink-LabVIEW</a></td>
    <td align="left" width="486">DobotLink 的 LabVIEW 驱动</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DebugTools">DebugTools</a></td>
    <td align="left" width="486">DobotSCStudio 通信调试 Qt 插件</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotVisionStudio_QtModule">DobotVisionStudio_QtModule</a></td>
    <td align="left" width="486">连接 Dobot 机器人与 Hikrobot 视觉的 Qt 模块</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DobotCameraCalibrate">DobotCameraCalibrate</a></td>
    <td align="left" width="486">相机标定工具</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/DRobotMaintenanceTool">DRobotMaintenanceTool</a></td>
    <td align="left" width="486">机器人维护工具</td>
  </tr>
  </tbody>
</table>

#### 应用示例

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Dobot_CRtrainer">Dobot_CRtrainer</a></td>
    <td align="left" width="486">CR5A 主手或 Quest 3 遥操作、双 RealSense、LeRobot 数据与 π0.5 训练</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Dobot_CRtrainer_Sim">Dobot_CRtrainer_Sim</a></td>
    <td align="left" width="486">CR5A + AG95 的 Isaac Sim 橙子抓取与 ACT 训练</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Dobot_Nova_Mobile">Dobot_Nova_Mobile</a></td>
    <td align="left" width="486">Nova 移动操作：Quest VR 遥操作、25 Hz 采集、LeRobot v3 与 π0.5</td>
  </tr>
  </tbody>
</table>

### 2. 双臂 AI 训练平台 · X-Trainer

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/x-trainer">x-trainer</a></td>
    <td align="left" width="486">X-Trainer 双臂机器人的 Isaac Lab 流水线：仿真、键盘与主手遥操作、30 Hz 数据采集，兼容 LeRobot</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_xtrainer">dobot_xtrainer</a></td>
    <td align="left" width="486">X-Trainer 的操作控制界面，用于遥操作与数据处理（GPL-3.0）</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/X-Trainer-Pi0.5-JAX">X-Trainer-Pi0.5-JAX</a></td>
    <td align="left" width="486">π0.5（JAX / OpenPI）全流程：数据、LeRobot 转换、微调或 LoRA、策略服务与真机推理</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/X-Trainer-Data-Teleoperation-UI">X-Trainer-Data-Teleoperation-UI</a></td>
    <td align="left" width="486">双臂遥操作 Web 控制台：录制、相机预览与 Diffusion Policy 推理</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/X-trainer-tube">X-trainer-tube</a></td>
    <td align="left" width="486">Isaac Sim / Isaac Lab 试管插入任务，附数据集与预训练策略评测</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/xtrainer-six-scenes">xtrainer-six-scenes</a></td>
    <td align="left" width="486">六个 Isaac Sim 场景与厂商 USD 资产，分卷打包</td>
  </tr>
  </tbody>
</table>

### 3. 足式机器人 · Rover X1-EDU

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_quad_sdk">dobot_quad_sdk</a></td>
    <td align="left" width="486">Rover X1 开发套件：底层走 CycloneDDS、高层走 gRPC，提供 C++ 与 Python</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_rover_simulation">dobot_rover_simulation</a></td>
    <td align="left" width="486">四足强化学习训练（基于 legged_gym / Isaac Gym）与 sim2real 部署</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_track">dobot_track</a></td>
    <td align="left" width="486">DobotTrack：面向四足人员跟随的目标锚定 VLA —— 训练、Habitat 评测与模型权重（<a href="https://dobot-team.github.io/dobottrack-web/">项目页</a> · <a href="https://arxiv.org/abs/2611.09041">arXiv</a>）</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_roam">dobot_roam</a></td>
    <td align="left" width="486">DobotRoam：一套共享 VLA 策略同时做漫游与运动意图导航（<a href="https://dobot-team.github.io/dobotroam-web/">项目页</a>）</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Team/dobot_ethernet_master_sdk">dobot_ethernet_master_sdk</a></td>
    <td align="left" width="486">以太网 UDP 实时伺服 SDK —— 最多 30 个电机、1 ms 通信周期（专有许可）</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_integrated">dobot_quad_integrated</a></td>
    <td align="left" width="486">Rover X1 综合示例：语音、深度避障、IMU 平衡与 RViz 的 ROS 2 工程</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_voice_control">dobot_quad_voice_control</a></td>
    <td align="left" width="486">Rover X1 语音示例：百度 ASR 指令经 Dobot SDK 执行</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_balance_control">dobot_quad_balance_control</a></td>
    <td align="left" width="486">Rover X1 平衡示例：基于底层 IMU 的横滚/俯仰补偿</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/dobot_quad_safety_guard">dobot_quad_safety_guard</a></td>
    <td align="left" width="486">Rover X1 避障示例：前后深度相机双向避障</td>
  </tr>
  </tbody>
</table>

### 4. 人形机器人 · ATOM、ATOM-W 与 LUMO

#### ATOM

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_atom_sdk">dobot_atom_sdk</a></td>
    <td align="left" width="486">高层 RPC + 底层 DDS 控制，附关节录制与手柄控制示例</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_atom_ros2">dobot_atom_ros2</a></td>
    <td align="left" width="486">ATOM 的 ROS 2 包</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_atom_urdf">dobot_atom_urdf</a></td>
    <td align="left" width="486">ATOM 的 URDF 模型</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/Atom-Pi0.5-JAX">Atom-Pi0.5-JAX</a></td>
    <td align="left" width="486">适配 ATOM 的 π0.5（JAX / OpenPI）流程：数据转换、微调、策略服务与真机推理</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/atom-locomotion-training">atom-locomotion-training</a></td>
    <td align="left" width="486">基于 Isaac Gym 的运动控制强化学习，带 MuJoCo sim2sim 环节</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/atom-locomotion-deploy">atom-locomotion-deploy</a></td>
    <td align="left" width="486">ATOM 上的 RL 策略运行时：500 Hz 控制环、100 Hz ONNX 推理</td>
  </tr>
  </tbody>
</table>

#### ATOM-W

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/shangchao-ATOM">shangchao-ATOM</a></td>
    <td align="left" width="486">商超分拣：YOLO 检测 + DDS 控制</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/light_detect-ATOMW">light_detect-ATOMW</a></td>
    <td align="left" width="486">灯光巡检：固定 + 腕部 RealSense、OCR 与按钮按压</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Edu/LightDetect-ATOM">LightDetect-ATOM</a></td>
    <td align="left" width="486">YOLO11 灯光识别：建图、导航与开关操作</td>
  </tr>
  </tbody>
</table>

#### LUMO

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-cpp">dobot-lumo-sdk-cpp</a></td>
    <td align="left" width="486">JSON-RPC + Fast DDS 的 C++ SDK，预编译 x86_64 / aarch64</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-py">dobot-lumo-sdk-py</a></td>
    <td align="left" width="486">Python（pybind11）封装，面向 Python 3.12</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/dobot-lumo-sdk-ros2">dobot-lumo-sdk-ros2</a></td>
    <td align="left" width="486">ROS 2 接口包，含 C++/Python 客户端与 Docker 镜像</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/lumo_rl_lab">lumo_rl_lab</a></td>
    <td align="left" width="486">LUMO P2 速度跟踪强化学习，基于 Isaac Lab + RSL-RL</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/lumo_rl_mjlab">lumo_rl_mjlab</a></td>
    <td align="left" width="486">mjlab（MuJoCo）上的平地速度跟踪示例</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/lumo_rl_deploy">lumo_rl_deploy</a></td>
    <td align="left" width="486">LUMO 策略的 sim2sim 与 sim2real 部署</td>
  </tr>
  </tbody>
</table>

### 数据、视觉与具身智能

<table>
  <thead>
  <tr>
    <th align="left" width="360">仓库</th>
    <th align="left" width="486">用途</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/Embodylink">Embodylink</a></td>
    <td align="left" width="486">机器人数据采集、标注与模型训练工具</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/embodied-dobot/DOBOT-ARISE">DOBOT-ARISE</a></td>
    <td align="left" width="486">ARISE 研究代码：冻结 VLA，学习一个小的残差策略（<a href="https://arxiv.org/abs/2612.05720">arXiv 2612.05720</a>）</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/dobot_ros2_vision">dobot_ros2_vision</a></td>
    <td align="left" width="486">EG0053-01 工作台的 ROS 2 视觉包</td>
  </tr>
  <tr>
    <td align="left" width="360"><a href="https://github.com/Dobot-Arm/voice_txt_command">voice_txt_command</a></td>
    <td align="left" width="486">语音 → 文本 → 机器人指令的端到端示例</td>
  </tr>
  </tbody>
</table>

## 社区

- **问题与反馈** —— 在对应仓库提 issue，附上机型、控制器版本和复现步骤。
- **产品信息** —— [dobot-robots.com](https://www.dobot-robots.com/)，含 [ATOM](https://www.dobot-robots.com/products/humanoid-robots/atom.html)、[LUMO](https://www.dobot-robots.com/products/humanoid-robots/lumo.html)、[MG400](https://www.dobot-robots.com/products/desktop-four-axis/mg400.html)、[CRA](https://www.dobot-robots.com/products/cra-series/dobot-cra-series.html)、[Nova](https://www.dobot-robots.com/products/nova-series/dobot-nova-series.html)、[Magician](https://www.dobot-robots.com/products/education/magician.html) 产品页。
- **商务支持** —— [联系 Dobot](https://www.dobot-robots.com/about/contact-us)。
- Dobot 的机器人软件分布在四个 GitHub 账号。

<table>
  <thead>
  <tr>
    <th align="left" width="220">账号</th>
    <th align="left" width="626">放什么</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td align="left" width="220"><a href="https://github.com/Dobot-Arm">Dobot-Arm</a></td>
    <td align="left" width="626">协作与桌面机械臂、ATOM、协议文档与工具</td>
  </tr>
  <tr>
    <td align="left" width="220"><a href="https://github.com/Dobot-Edu">Dobot-Edu</a></td>
    <td align="left" width="626">教学项目、VLA 与遥操作流程、应用示例</td>
  </tr>
  <tr>
    <td align="left" width="220"><a href="https://github.com/Dobot-Team">Dobot-Team</a></td>
    <td align="left" width="626">Rover X1 机器人，以及 DobotTrack / DobotRoam 研究</td>
  </tr>
  <tr>
    <td align="left" width="220"><a href="https://github.com/embodied-dobot">embodied-dobot</a></td>
    <td align="left" width="626">LUMO 人形机器人、ATOM 运动控制强化学习、遥操作与数据工具</td>
  </tr>
  </tbody>
</table>

许可按仓库区分：多数是 MIT 或 Apache-2.0，教学示例多数暂无 LICENSE 文件，个别为专有许可 —— 复用代码前先确认。DOBOT 是 Dobot Robotics 的注册商标。各仓库代码按各自 LICENSE 以「原样」提供。
