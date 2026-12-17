# 第 9 章 · ROS 2 系统集成

[首页](../README.md) · [路线](../ROADMAP.md) · [上一章](../08_Reinforcement_Learning/README.md)

复用巡检车的话题接口和机械臂的关节可视化经验，保留原生控制循环。

## 学习顺序

1. 只读通信桥（计划）
2. 关节与 IMU 消息（计划）
3. TF 与 RViz2（计划）
4. 速度指令与失联处理（计划）

## 动手任务

先回放数据发布关节状态和 IMU，检查单位、时间戳、坐标系及话题频率。

## 验收条件

RViz2 姿态与记录一致，能在模拟断连时验证超时行为。

[填写实验记录](../docs/experiments/README.md) · [记录问题](../docs/problems/README.md)
