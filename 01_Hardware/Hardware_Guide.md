# MicroDuck 飞特版硬件实物图鉴

[第一章](README.md) · [第 1 课：追踪右膝指令](01_Architecture/README.md) · [第 2 课：位置反馈](02_HD1910/README.md)

第一次看整机，先找出 **ZERO 3W、HAT、HUB、躯干 IMU 和 HD1910**。下图来自 kissqy 的装配资料，点击任意照片可看大图。照片用于识别器件，本机的配置和标定仍需核对。

## 1. 对着全家福找硬件

<a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/microduck-hardware-kit.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/microduck-hardware-kit.webp" width="900" alt="MicroDuck 飞特版套件全景，含舵机、主控、板卡、电池和外围器件"></a>

| 看图位置 | 名称与参考型号 | 辨认要点 |
|---|---|---|
| 上方中央 | 飞特 HD-1910-C001 × 15 | 三排黑色小舵机，每排五只。外壳可见 HD1910M 字样，完整型号以包装和订单为准 |
| 左上、右上 | 盖世小鸡启明星 2、NP-F550 双充 | 左边白色手柄，右边黑色双槽充电器 |
| 舵机下方，左起第一块 | HAT Rev.A 扩展板 | 长方形绿板，一边有两行排针孔，另一边有多个小插座 |
| HAT 右侧 | FT6 躯干 IMU 模块 | 近方形小绿板，四角有固定孔，中间可见一颗多引脚芯片 |
| 中间 U 形板 | FACE M4 鸭脸集成板 | 两侧有圆孔，属于可选头部扩展，别把它认成躯干 IMU |
| HAT 正下方 | Radxa ZERO 3W | 主板有金属接口和 Rockchip 芯片 |
| 躯干 IMU 正下方 | HUB V3 分线板 | 中间有醒目的圆柱电容，周围分布白色接口 |
| HUB 右侧 | 香蕉取电板 | 侧视可见两根金色插针 |
| 右侧 | NP-F550 电池、3525 腔体扬声器 | 两块黑色长方体是电池，下方带红黑线的是扬声器 |
| 下方左侧 | IMX219 160° 摄像头 | 小镜头连着橙色柔性排线 |

## 2. 五个核心模块装在哪里？

| 装配照片 | 型号、位置与作用 |
|---|---|
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/head-assembly/03a-zero-mount-white.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/head-assembly/03a-zero-mount-white.webp" width="340" alt="ZERO 3W 固定在头部支架上"></a> | **Radxa ZERO 3W · 主控**<br>装在头部，运行 Linux 和 robotd。你的方案为 4 GB 内存、32 GB eMMC，作者清单参考款为 1 GB、无 eMMC。仅凭照片无法确认容量。 |
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/hat-reva-amp20-tof-pinout.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/hat-reva-amp20-tof-pinout.webp" width="340" alt="HAT Rev.A 接口标注"></a> | **HAT Rev.A · 主控扩展板**<br>对齐 ZERO 的 40 针接口。负责串口电气转换、主控供电转换及外设连接。 |
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/body-assembly/torso-04-studio.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/body-assembly/torso-04-studio.webp" width="340" alt="躯干部位的 HUB 分线板和四路接线"></a> | **HUB V3 · 分线板**<br>安装在躯干，分配舵机总线和电源。找中间的 1000 µF 电容最容易。 |
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/body-assembly/torso-06-studio.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/body-assembly/torso-06-studio.webp" width="340" alt="躯干 IMU 固定在电池仓背板"></a> | **FT6 躯干 IMU · ID 200**<br>装在电池仓背板。LSM6DSV16X 负责惯性测量，STM32G031F8P6 处理数据和总线通信。FT6 指配套固件。 |
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/body-assembly/torso-01-studio.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/body-assembly/torso-01-studio.webp" width="340" alt="左右髋部的两只 HD1910 舵机"></a> | **HD-1910-C001 · 关节执行器**<br>图中是髋部两只舵机。整机左右腿各 5 只，头颈和鸭嘴共 5 只。右膝 ID 13 是计划编号，实机需读回确认。 |

### HAT 和 HUB 怎么区分？

<a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/head-assembly/03b-hat-stack-white.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/head-assembly/03b-hat-stack-white.webp" width="560" alt="HAT 叠装在 ZERO 3W 上的实物照片"></a>

上图中与 ZERO 叠在一起的是 **HAT**。沿总线往躯干找，带大电容、向多个方向分线的是 **HUB**。排查时先看安装位置，再看丝印和接口。

## 3. 电源和头部外设

| 实物图 | 识别与用途 |
|---|---|
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/boards/banana-battery-front-white.jpg"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/boards/banana-battery-front-white.jpg" width="320" alt="香蕉取电板和 NP-F550 电池触点"></a> | **NP-F550 与取电板**。金色插针接触电池端子，取电板把电源引到 HUB。图中电池参考容量为采购清单所列的 2200 mAh。 |
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/head-assembly/02a-imx219-white.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/head-assembly/02a-imx219-white.webp" width="320" alt="IMX219 摄像头与排线"></a> | **IMX219 160°**。通过 MIPI CSI 连接 ZERO，提供彩色图像。 |
| <a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/hat-tof-r2-j5.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/hat-tof-r2-j5.webp" width="320" alt="HAT J5 与独立 ToF R2 模块"></a> | **ToF R2 测距板**。图中四芯线连接 HAT 的 J5。方案参考芯片为 VL53L5CX，具体芯片以到手板卡版本为准。 |

## 4. 从整机图追踪两条线路

<a href="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/tutorials/hardware-battery-wiring-white-20261206-v2.webp"><img src="https://raw.githubusercontent.com/kissqy/Microduck-kissqy/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets/tutorials/hardware-battery-wiring-white-20261206-v2.webp" width="880" alt="电池供电模式下的硬件连接参考图"></a>

- **供电**　NP-F550 → 取电板 → HUB → 舵机。主控由匹配的转换电路提供 5 V。
- **通信**　ZERO 3W ↔ HAT ↔ HUB ↔ 舵机和躯干 IMU。

> 首次接线前断电核对 PCB 版本、丝印、线束针序和极性。不要根据照片中插头朝向猜针序，也不要把 2S 电池直接接到主控的 5 V 引脚。

**自测**　遮住表格右栏，分别指出负责计算目标、分配总线、测量躯干倾斜和反馈膝关节角度的器件。再回到[第一课](01_Architecture/README.md)画出右膝的反馈路径。

## 图片与资料来源

实物照片及接口标注图由 [kissqy / Microduck-kissqy](https://github.com/kissqy/Microduck-kissqy/tree/b9bf3635b82f1e4de4049c4d89af6af6a7b6c26c/docs/assets) 提供，图片链接固定到该版本。照片展示作者的参考套件，未进行本机实物验收。

[采购清单](https://kissqy.github.io/Microduck-kissqy/build/shopping.html) · [装配实拍](https://kissqy.github.io/Microduck-kissqy/build/assembly.html) · [板卡工程](https://github.com/kissqy/Microduck-kissqy/tree/main/hardware) · [飞特型号资料](https://ftservo.github.io/ftservo-wiki/products/models/hd-1910-c001/main/)
