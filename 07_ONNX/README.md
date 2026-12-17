# 第 7 章 · ONNX 运动策略推理

[首页](../README.md) · [路线](../ROADMAP.md) · [上一章](../06_MicroDuck/README.md) · [下一章](../08_Reinforcement_Learning/README.md)

用 NumPy 拼接观测量，用同一组数据分别运行 Python 和原控制程序。

## 学习顺序

1. 前向传播（计划）
2. ONNX Runtime（计划）
3. 61 维观测（计划）
4. 14 维动作映射（计划）
5. 离线回放（计划）

## 动手任务

用同一模型与同一帧输入比对原始动作，再比较缩放后的目标。检查鸭嘴占位和上一帧动作。

## 验收条件

报告输入顺序、形状和最大绝对误差，能定位差异发生在推理前还是后处理。

[填写实验记录](../docs/experiments/README.md) · [记录问题](../docs/problems/README.md)
