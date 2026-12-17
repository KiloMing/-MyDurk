# 独立开发工程

[返回首页](../README.md)

当同一模块被多个实验复用时，再将其提取到这里。首个计划模块是 C++ 舵机驱动 servo_driver，随后是 imu_driver、motion_control 和 policy_runtime。

每个工程写明构建方式、最小示例、输入输出单位、异常行为和测试范围。章节示例引用正式实现，避免两份驱动各自演化。
