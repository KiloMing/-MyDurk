# 参考资料与版本

[返回首页](../../README.md)

| 入口 | 用途 |
|---|---|
| [Radxa ZERO 3W](https://docs.radxa.com/en/zero/zero3) | 型号、接口、启动介质与供电 |
| [飞特 HD-1910-C001](https://ftservo.github.io/ftservo-wiki/products/models/hd-1910-c001/main/) | 型号参数与结构 |
| [飞特版硬件](https://github.com/kissqy/Microduck-kissqy/tree/main/hardware) | 按实物版本查 HAT、HUB 和 FT6 |
| [机械结构](https://github.com/AiBoBoMaker/MicroDuck-BoBoRedesign) | 核对打印件与关节装配 |
| [发布记录](https://github.com/kissqy/Microduck-kissqy/releases) | 对照镜像、中控与固件 |

## V340 源码阅读顺序

1. [feetech.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/duck-control/src/feetech.rs)　同步读写与位置换算
2. [model.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/duck-control/src/model.rs)　关节顺序与鸭嘴索引
3. [imu.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/duck-control/src/imu.rs)　姿态解码
4. [obs.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/duck-control/src/obs.rs)　观测量排列
5. [policy.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/duck-control/src/policy.rs)　模型形状校验
6. [control.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/robotd/src/control.rs)　动作缩放和目标计算
7. [main.rs](https://github.com/kissqy/Microduck-kissqy/blob/main/versions/v340/firmware/robotd/src/main.rs)　主循环与状态切换

以 R3 / V340 / control.128 作为文档对照组合。记录实验时填写实际版本、上游提交和模型校验值，避免跨版本套用关节索引。第三方硬件、代码、模型和图片保留各自的许可条件，使用前查看[上游许可](https://github.com/kissqy/Microduck-kissqy/blob/main/LICENSE)。本仓库初版只提供学习资料、独立演算程序和外部链接。
