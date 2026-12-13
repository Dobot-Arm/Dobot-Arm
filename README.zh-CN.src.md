<!-- README.zh-CN.md 的源文件。改这里，然后运行：python3 scripts/build_readme.py -->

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

| 你的机器人 | 接口 | 从这里开始 |
|:--|:--|:--|
| MG400 · M1Pro | TCP/IP 四轴 | [TCP-IP-4Axis-Python](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python) |
| CR 系列 · Nova | TCP/IP 六轴 V3 | [TCP-IP-Python-V3](https://github.com/Dobot-Arm/TCP-IP-Python-V3) |
| CRA 系列 · E6 | TCP/IP 六轴 V4 | [TCP-IP-Python-V4](https://github.com/Dobot-Arm/TCP-IP-Python-V4) |
| CRA · E6 · Nova | ROS 2 Humble | [DOBOT_6Axis_ROS2_V4](https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4) |
| X-Trainer | 遥操作界面 · Isaac Lab | [dobot_xtrainer](https://github.com/Dobot-Arm/dobot_xtrainer) · [x-trainer](https://github.com/embodied-dobot/x-trainer) |
| Magician | ROS 1（老款） | [Magician_ROS](https://github.com/Dobot-Arm/Magician_ROS) |
| Rover X1 | CycloneDDS · gRPC | [dobot_quad_sdk](https://github.com/Dobot-Team/dobot_quad_sdk) |
| ATOM | RPC + DDS | [dobot_atom_sdk](https://github.com/Dobot-Arm/dobot_atom_sdk) |
| LUMO | JSON-RPC + Fast DDS | [dobot-lumo-sdk-cpp](https://github.com/embodied-dobot/dobot-lumo-sdk-cpp) |

## 仓库一览

### 1. 协作与桌面机械臂 · Dobot-Arm

#### 通信协议

| 协议 | 适用机型 | 仓库 |
|:--|:--|:--|
| TCP/IP 四轴 | MG400 · M1Pro | [TCP-IP-Protocol-4AXis](https://github.com/Dobot-Arm/TCP-IP-Protocol-4AXis) |
| TCP/IP 六轴 V3 | CR 系列 · Nova | [TCP-IP-Protocol-6AXis-V3](https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V3) |
| TCP/IP 六轴 V4 | CRA 系列 · E6 | [TCP-IP-Protocol-6AXis-V4](https://github.com/Dobot-Arm/TCP-IP-Protocol-6AXis-V4) |

#### 各语言 SDK

| 语言          | 四轴 MG400 · M1Pro                                                          | 六轴 V3 CR · Nova                                                     | 六轴 V4 CRA · E6                                                                        |
| :---------- | :------------------------------------------------------------------------ | :------------------------------------------------------------------ | :------------------------------------------------------------------------------------ |
| **Python**  | [TCP-IP-4Axis-Python](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python)   | [TCP-IP-Python-V3](https://github.com/Dobot-Arm/TCP-IP-Python-V3)   | [TCP-IP-Python-V4](https://github.com/Dobot-Arm/TCP-IP-Python-V4)                     |
| **C++**     | [TCP-IP-4Axis-CPP](https://github.com/Dobot-Arm/TCP-IP-4Axis-CPP)         | [TCP-IP-CR-CPP-V3](https://github.com/Dobot-Arm/TCP-IP-CR-CPP-V3)   | [TCP-IP-CR-CPP-V4](https://github.com/Dobot-Arm/TCP-IP-CR-CPP-V4)                     |
| **C#**      | [TCP-IP-4Axis-CSharp](https://github.com/Dobot-Arm/TCP-IP-4Axis-CSharp)   | [TCP-IP-V3-CSharp](https://github.com/Dobot-Arm/TCP-IP-V3-CSharp)   | [TCP-IP-V4-CSharp](https://github.com/Dobot-Arm/TCP-IP-V4-CSharp)                     |
| **Java**    | [TCP-IP-4Axis-Java](https://github.com/Dobot-Arm/TCP-IP-4Axis-Java)       | [TCP-IP-CR-Java](https://github.com/Dobot-Arm/TCP-IP-CR-Java)       | [TCP-IP-CRA-E6-Java-main](https://github.com/Dobot-Arm/TCP-IP-CRA-E6-Java-main)       |
| **MATLAB**  | [TCP-IP-4Axis-MATLAB](https://github.com/Dobot-Arm/TCP-IP-4Axis-MATLAB)   | [TCP-IP-CR-MATLAB](https://github.com/Dobot-Arm/TCP-IP-CR-MATLAB)   | [TCP-IP-V4-MATLAB](https://github.com/Dobot-Arm/TCP-IP-V4-MATLAB)                     |
| **LabVIEW** | [TCP-IP-4Axis-LabVIEW](https://github.com/Dobot-Arm/TCP-IP-4Axis-LabVIEW) | [TCP-IP-CR-LabVIEW](https://github.com/Dobot-Arm/TCP-IP-CR-LabVIEW) | [TCP-IP-CRA-E6-LabVIEW-main](https://github.com/Dobot-Arm/TCP-IP-CRA-E6-LabVIEW-main) |
| **Android** | [TCP-IP-4Axis-Android](https://github.com/Dobot-Arm/TCP-IP-4Axis-Android) | [TCP-IP-CR-Android](https://github.com/Dobot-Arm/TCP-IP-CR-Android) | —                                                                                     |

#### ROS 与 ROS 2

| 包 | 适用机型 | 版本 |
|:--|:--|:--|
| [DOBOT_6Axis_ROS2_V4](https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V4) | CRA · E6 · Nova | ROS 2 Humble · MoveIt · Gazebo |
| [DOBOT_6Axis_ROS2_V3](https://github.com/Dobot-Arm/DOBOT_6Axis_ROS2_V3) | CR · Nova | ROS 2 |
| [TCP-IP-ROS-6AXis](https://github.com/Dobot-Arm/TCP-IP-ROS-6AXis) | CR · CRA · E6 · Nova | ROS 1 Kinetic / Melodic / Noetic |
| [MG400_ROS](https://github.com/Dobot-Arm/MG400_ROS) | MG400 | ROS 1 |
| [M1Pro-ROS](https://github.com/Dobot-Arm/M1Pro-ROS) | M1Pro | ROS 1 |
| [Magician_ROS](https://github.com/Dobot-Arm/Magician_ROS) | Magician | ROS 1 |

#### 工具与示例

| 仓库 | 用途 |
|:--|:--|
| [DobotLink](https://github.com/Dobot-Arm/DobotLink) | 上位机通信工具包，提供 LabVIEW 绑定 |
| [DobotLink-LabVIEW](https://github.com/Dobot-Arm/DobotLink-LabVIEW) | DobotLink 的 LabVIEW 驱动 |
| [DebugTools](https://github.com/Dobot-Arm/DebugTools) | DobotSCStudio 通信调试 Qt 插件 |
| [DobotVisionStudio_QtModule](https://github.com/Dobot-Arm/DobotVisionStudio_QtModule) | 连接 Dobot 机器人与 Hikrobot 视觉的 Qt 模块 |
| [DobotCameraCalibrate](https://github.com/Dobot-Arm/DobotCameraCalibrate) | 相机标定工具 |
| [DRobotMaintenanceTool](https://github.com/Dobot-Arm/DRobotMaintenanceTool) | 机器人维护工具 |

#### 应用示例

| 仓库 | 用途 |
|:--|:--|
| [Dobot_CRtrainer](https://github.com/Dobot-Edu/Dobot_CRtrainer) | CR5A 主手或 Quest 3 遥操作、双 RealSense、LeRobot 数据与 π0.5 训练 |
| [Dobot_CRtrainer_Sim](https://github.com/Dobot-Edu/Dobot_CRtrainer_Sim) | CR5A + AG95 的 Isaac Sim 橙子抓取与 ACT 训练 |
| [Dobot_Nova_Mobile](https://github.com/Dobot-Edu/Dobot_Nova_Mobile) | Nova 移动操作：Quest VR 遥操作、25 Hz 采集、LeRobot v3 与 π0.5 |

### 2. 双臂 AI 训练平台 · X-Trainer

| 仓库 | 用途 |
|:--|:--|
| [x-trainer](https://github.com/embodied-dobot/x-trainer) | X-Trainer 双臂机器人的 Isaac Lab 流水线：仿真、键盘与主手遥操作、30 Hz 数据采集，兼容 LeRobot |
| [dobot_xtrainer](https://github.com/Dobot-Arm/dobot_xtrainer) | X-Trainer 的操作控制界面，用于遥操作与数据处理（GPL-3.0） |
| [X-Trainer-Pi0.5-JAX](https://github.com/Dobot-Edu/X-Trainer-Pi0.5-JAX) | π0.5（JAX / OpenPI）全流程：数据、LeRobot 转换、微调或 LoRA、策略服务与真机推理 |
| [X-Trainer-Data-Teleoperation-UI](https://github.com/Dobot-Edu/X-Trainer-Data-Teleoperation-UI) | 双臂遥操作 Web 控制台：录制、相机预览与 Diffusion Policy 推理 |
| [X-trainer-tube](https://github.com/Dobot-Edu/X-trainer-tube) | Isaac Sim / Isaac Lab 试管插入任务，附数据集与预训练策略评测 |
| [xtrainer-six-scenes](https://github.com/Dobot-Edu/xtrainer-six-scenes) | 六个 Isaac Sim 场景与厂商 USD 资产，分卷打包 |

### 3. 足式机器人 · Rover X1-EDU

| 仓库 | 用途 |
|:--|:--|
| [dobot_quad_sdk](https://github.com/Dobot-Team/dobot_quad_sdk) | Rover X1 开发套件：底层走 CycloneDDS、高层走 gRPC，提供 C++ 与 Python |
| [dobot_rover_simulation](https://github.com/Dobot-Team/dobot_rover_simulation) | 四足强化学习训练（基于 legged_gym / Isaac Gym）与 sim2real 部署 |
| [dobot_track](https://github.com/Dobot-Team/dobot_track) | DobotTrack：面向四足人员跟随的目标锚定 VLA —— 训练、Habitat 评测与模型权重（[项目页](https://dobot-team.github.io/dobottrack-web/) · [arXiv](https://arxiv.org/abs/2611.09041)） |
| [dobot_roam](https://github.com/Dobot-Team/dobot_roam) | DobotRoam：一套共享 VLA 策略同时做漫游与运动意图导航（[项目页](https://dobot-team.github.io/dobotroam-web/)） |
| [dobot_ethernet_master_sdk](https://github.com/Dobot-Team/dobot_ethernet_master_sdk) | 以太网 UDP 实时伺服 SDK —— 最多 30 个电机、1 ms 通信周期（专有许可） |
| [dobot_quad_integrated](https://github.com/Dobot-Edu/dobot_quad_integrated) | Rover X1 综合示例：语音、深度避障、IMU 平衡与 RViz 的 ROS 2 工程 |
| [dobot_quad_voice_control](https://github.com/Dobot-Edu/dobot_quad_voice_control) | Rover X1 语音示例：百度 ASR 指令经 Dobot SDK 执行 |
| [dobot_quad_balance_control](https://github.com/Dobot-Edu/dobot_quad_balance_control) | Rover X1 平衡示例：基于底层 IMU 的横滚/俯仰补偿 |
| [dobot_quad_safety_guard](https://github.com/Dobot-Edu/dobot_quad_safety_guard) | Rover X1 避障示例：前后深度相机双向避障 |

### 4. 人形机器人 · ATOM、ATOM-W 与 LUMO

#### ATOM

| 仓库 | 用途 |
|:--|:--|
| [dobot_atom_sdk](https://github.com/Dobot-Arm/dobot_atom_sdk) | 高层 RPC + 底层 DDS 控制，附关节录制与手柄控制示例 |
| [dobot_atom_ros2](https://github.com/Dobot-Arm/dobot_atom_ros2) | ATOM 的 ROS 2 包 |
| [dobot_atom_urdf](https://github.com/Dobot-Arm/dobot_atom_urdf) | ATOM 的 URDF 模型 |
| [Atom-Pi0.5-JAX](https://github.com/Dobot-Edu/Atom-Pi0.5-JAX) | 适配 ATOM 的 π0.5（JAX / OpenPI）流程：数据转换、微调、策略服务与真机推理 |
| [atom-locomotion-training](https://github.com/embodied-dobot/atom-locomotion-training) | 基于 Isaac Gym 的运动控制强化学习，带 MuJoCo sim2sim 环节 |
| [atom-locomotion-deploy](https://github.com/embodied-dobot/atom-locomotion-deploy) | ATOM 上的 RL 策略运行时：500 Hz 控制环、100 Hz ONNX 推理 |

#### ATOM-W

| 仓库 | 用途 |
|:--|:--|
| [shangchao-ATOM](https://github.com/Dobot-Edu/shangchao-ATOM) | 商超分拣：YOLO 检测 + DDS 控制 |
| [light_detect-ATOMW](https://github.com/Dobot-Edu/light_detect-ATOMW) | 灯光巡检：固定 + 腕部 RealSense、OCR 与按钮按压 |
| [LightDetect-ATOM](https://github.com/Dobot-Edu/LightDetect-ATOM) | YOLO11 灯光识别：建图、导航与开关操作 |

#### LUMO

| 仓库 | 用途 |
|:--|:--|
| [dobot-lumo-sdk-cpp](https://github.com/embodied-dobot/dobot-lumo-sdk-cpp) | JSON-RPC + Fast DDS 的 C++ SDK，预编译 x86_64 / aarch64 |
| [dobot-lumo-sdk-py](https://github.com/embodied-dobot/dobot-lumo-sdk-py) | Python（pybind11）封装，面向 Python 3.12 |
| [dobot-lumo-sdk-ros2](https://github.com/embodied-dobot/dobot-lumo-sdk-ros2) | ROS 2 接口包，含 C++/Python 客户端与 Docker 镜像 |
| [lumo_rl_lab](https://github.com/embodied-dobot/lumo_rl_lab) | LUMO P2 速度跟踪强化学习，基于 Isaac Lab + RSL-RL |
| [lumo_rl_mjlab](https://github.com/embodied-dobot/lumo_rl_mjlab) | mjlab（MuJoCo）上的平地速度跟踪示例 |
| [lumo_rl_deploy](https://github.com/embodied-dobot/lumo_rl_deploy) | LUMO 策略的 sim2sim 与 sim2real 部署 |

### 数据、视觉与具身智能

| 仓库 | 用途 |
|:--|:--|
| [Embodylink](https://github.com/Dobot-Arm/Embodylink) | 机器人数据采集、标注与模型训练工具 |
| [DOBOT-ARISE](https://github.com/embodied-dobot/DOBOT-ARISE) | ARISE 研究代码：冻结 VLA，学习一个小的残差策略（[arXiv 2612.05720](https://arxiv.org/abs/2612.05720)） |
| [dobot_ros2_vision](https://github.com/Dobot-Arm/dobot_ros2_vision) | EG0053-01 工作台的 ROS 2 视觉包 |
| [voice_txt_command](https://github.com/Dobot-Arm/voice_txt_command) | 语音 → 文本 → 机器人指令的端到端示例 |

## 社区

- **问题与反馈** —— 在对应仓库提 issue，附上机型、控制器版本和复现步骤。
- **产品信息** —— [dobot-robots.com](https://www.dobot-robots.com/)，含 [ATOM](https://www.dobot-robots.com/products/humanoid-robots/atom.html)、[LUMO](https://www.dobot-robots.com/products/humanoid-robots/lumo.html)、[MG400](https://www.dobot-robots.com/products/desktop-four-axis/mg400.html)、[CRA](https://www.dobot-robots.com/products/cra-series/dobot-cra-series.html)、[Nova](https://www.dobot-robots.com/products/nova-series/dobot-nova-series.html)、[Magician](https://www.dobot-robots.com/products/education/magician.html) 产品页。
- **商务支持** —— [联系 Dobot](https://www.dobot-robots.com/about/contact-us)。
- Dobot 的机器人软件分布在四个 GitHub 账号。

| 账号 | 放什么 |
|:--|:--|
| [Dobot-Arm](https://github.com/Dobot-Arm) | 协作与桌面机械臂、ATOM、协议文档与工具 |
| [Dobot-Edu](https://github.com/Dobot-Edu) | 教学项目、VLA 与遥操作流程、应用示例 |
| [Dobot-Team](https://github.com/Dobot-Team) | Rover X1 机器人，以及 DobotTrack / DobotRoam 研究 |
| [embodied-dobot](https://github.com/embodied-dobot) | LUMO 人形机器人、ATOM 运动控制强化学习、遥操作与数据工具 |

许可按仓库区分：多数是 MIT 或 Apache-2.0，教学示例多数暂无 LICENSE 文件，个别为专有许可 —— 复用代码前先确认。DOBOT 是 Dobot Robotics 的注册商标。各仓库代码按各自 LICENSE 以「原样」提供。
