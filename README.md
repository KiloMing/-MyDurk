# MyDurk · 双足机器人开发与运动控制

从一只 HD1910 舵机的位置反馈开始，逐步完成双腿建模、姿态解算、实机复现和运动策略训练。

**当前进度**　第一章前两节已开放，实机实验待验证。第一次学习只需要纸笔和 Python 3。

[开始第 1 课](01_Hardware/01_Architecture/README.md) · [第 2 课与离线实验](01_Hardware/02_HD1910/README.md) · [16 周路线](ROADMAP.md) · [更新记录](CHANGELOG.md)

## 今天先解决一个问题

右膝舵机收到位置目标后，主控怎么知道它真的动了？先在第 1 课找出反馈路径，再到第 2 课计算目标与实测之间的误差。能解释这两件事，就可以开始学串口读数。

## 学习导航

| 章 | 主题 | 建议周次 | 进度 |
|---|---|---|---|
| 1 | [硬件架构与开发环境](01_Hardware/README.md) | 1 | 前两节可学 |
| 2 | [飞特总线舵机驱动](02_Servo_Driver/README.md) | 2–3 | 已列计划 |
| 3 | [双腿运动学与建模](03_Kinematics/README.md) | 4–5 | 已列计划 |
| 4 | [躯干姿态与 IMU](04_IMU/README.md) | 6–7 | 已列计划 |
| 5 | [平衡控制入门](05_Balance_Control/README.md) | 8–9 | 已列计划 |
| 6 | [原工程复现与源码阅读](06_MicroDuck/README.md) | 10–11 | 已列计划 |
| 7 | [ONNX 运动策略推理](07_ONNX/README.md) | 12–13 | 已列计划 |
| 8 | [仿真与强化学习](08_Reinforcement_Learning/README.md) | 14–16 起 | 已列计划 |
| 9 | [ROS 2 系统集成](09_ROS2/README.md) | 后续 | 已列计划 |

## 硬件与控制链路

以 MicroDuck 飞特版 V340 为源码阅读基线。板卡版本、设备 ID 和关节标定以本机核对结果为准。下图只表示功能关系。

```mermaid
flowchart TD
    A[手柄或电脑] --> B[ZERO 3W 上的 robotd]
    B --> C[构建观测并运行 ONNX]
    C --> D[目标换算与安全检查]
    D --> E[HAT 与 HUB]
    E --> F[15 个 HD1910]
    F -->|关节反馈| E
    G[躯干 FT6 IMU] --> E
    E -->|状态回读| B
```

V340 的步态策略用 61 个输入量计算 14 个动作，鸭嘴独立控制。读图时可以先把策略当作一个函数，重点跟踪输入和输出。[参考资料与版本](docs/references/README.md)

## 开发和复盘

- 章节目录保留学习过程和小实验。[独立工程](projects/README.md)收录可复用模块，[工具](tools/README.md)收录数据处理与离线检查程序。
- 每次开发写一份[每日记录](docs/daily/README.md)，实验附[测量结果](docs/experiments/README.md)，失败现象保留在[问题记录](docs/problems/README.md)。
- 第七天做[每周复盘](docs/weekly/README.md)。[图片与数据](docs/assets/README.md)注明采集条件。
- 当前暂无实机运行结论。以后分开记录离线验证、仿真结果和实机结果。
