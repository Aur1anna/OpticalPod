## 2592×1944智能可见光吊舱产品说明书 V1.0

**北京小眼探索科技有限公司**
www.tinyhands-tech.com

---

## 目录
1. 产品概述
2. 主要功能
3. 硬件实物
4. 性能指标
5. 电气接口
6. 通讯协议
7. 上位机软件操作说明

---
@北京小眼探索科技有限公司2024保留一切权利。

本手册全部内容，包括文字、图片、图形等均归属于北京小眼探索科技有限公司（以下简称“本公司”或“小眼探索”）。未经书面许可，任何人不得复制、影印、翻译、传播本手册的全部或部分内容。

本手册描述的产品仅供中国大陆地区销售和使用参考。手册中所提供照片、图形、图表和插图等，仅用于解释和说明目的，与具体产品可能存在差异，请以最终实物为准，本公司尽力确保本手册上的内容准确。

因产品版本升级或其他需要，本公司可能对本手册进行更新，如您需要最新版手册，请与我司联系。小眼探索建议您在专业人员的指导下使用本手册。

### 版本说明
| 版本 | 时间       | 说明     |
| :--- | :--------- | :------- |
| V1.0 | 2024-09-05 | 修订版本 |

---

## 1 产品概述

TS-EOP 65 智能可见光吊舱可安装于中、小型无人机，用于执行搜索、侦察、监视等任务。集成高清可见光相机，采用高性能边缘计算硬件平台，实时感知敏感地带的目标信息。

## 2 主要功能
1) 提供高清可见光视频图像；
2) 具有在运动载体上对视轴进行稳定的功能（两轴稳定）；
3) 人工操作瞄准线运动，锁定目标并对目标进行自动跟踪；
4) 准确实时地报告瞄准线框架角位置和视线角速度；
5) 可对地面和空中目标进行搜索、监视；
6) 可以将光电转塔的状态信息对外输出；
7) 可以接收系统外设备发出的指令信息；
8) 可以从外部系统中接收目标框架角位置信号，使瞄准线随动该框架角位置。

---

## 3 硬件实物
![[assets/Pasted image 20261026144016.png]]
> **[图片：图1 TS-EOP 65产品外观]**

![[assets/Pasted image 20261026144025.png]]
> **[图片：图2 TS-EOP 65产品尺寸(单位：mm)]**

---

## 4 性能指标

表1 性能指标

| 性能指标          | 参数                           |
| :------------ | :--------------------------- |
| 探测器类别         | 彩色CMOS                       |
| 分辨率           | 2592×1944                    |
| 帧率（Hz）        | 50                           |
| 焦距（mm）        | 25                           |
| 视场角（°）        | 可见光：11.8°×8.8°               |
| 探测距离（m）       | 2km（车）                       |
| 伺服系统隔离度       | 5%                           |
| 最大跟踪角速度（°/s）  | 方位：20°/s<br>俯仰：20°/s         |
| 视线角速度精度（°/s）  | 0.3°/s                       |
| 框架角精度°        | 0.1°                         |
| 框架角范围°        | 方位：-90°～+90°<br>俯仰：-80°～+50° |
| 跟踪及压缩模块帧频（Hz） | ≥30                          |
| 图像压缩输出接口      | 百兆网（h.264/rtsp协议）            |
| 电源系统供电（V）     | 28                           |
| 最大功耗(W)       | 15                           |
| 重量（g）         | 300                          |
| 轮廓尺寸（mm）      | Φ65×85                       |

---

## 5 电气接口
![[assets/Pasted image 20261026144050.png]]
> **[图片：图3 J30J实物图]**

表2 外部电气接口（J30J-21ZKP）

| 节点号 | 插座信号   | 特性                     | 信号来源 | 信号去向 |
| :----- | :--------- | :----------------------- | :------- | :------- |
| 1      | RJ45_TXD+  | 网络视频按照RTSP协议执行 | 小吊舱   | 数据链   |
| 2      | RJ45_TXD-  | 网络视频按照RTSP协议执行 | 小吊舱   | 数据链   |
| 3      | RJ45_RXD+  | 网络视频按照RTSP协议执行 | 数据链   | 小吊舱   |
| 4      | RJ45_RXD-  | 网络视频按照RTSP协议执行 | 数据链   | 小吊舱   |
| 5      | 悬空备用   |                          |          |          |
| 6      | 悬空备用   |                          |          |          |
| 7      | RS422_TXD+ | 0V~5V                    | 小吊舱   | 计算机   |
| 8      | RS422_TXD- | 0V~5V                    | 小吊舱   | 计算机   |
| 9      | RS422_RXD+ | 0V~5V                    | 计算机   | 小吊舱   |
| 10     | RS422_RXD- | 0V~5V                    | 计算机   | 小吊舱   |
| 11     | 28V        | 26V~30V                  | 热电池   | 小吊舱   |
| 12     | 28V        | 26V~30V                  | 热电池   | 小吊舱   |
| 13     | 悬空备用   |                          |          |          |
| 14     | 悬空备用   |                          |          |          |
| 15     | 28V_GND    | 0V                       | 热电池   | 小吊舱   |
| 16     | 28V_GND    | 0V                       | 热电池   | 小吊舱   |
| 17     | 悬空备用   |                          |          |          |
| 18     | 悬空备用   |                          |          |          |
| 19     | JTag_DIO   | 3.3V                     | 测试设备 |          |
| 20     | JTag_CLK   | 3.3V                     | 测试设备 |          |
| 21     | JTag_GND   | 0V                       | 测试设备 |          |

---

## 6 通讯协议

* 异步RS422全双工串口
* 通讯波特率 115200bps
* 数据每字节为10位：1位起始位，8位数据位，1位停止位，无奇偶校验
* 注：低字节在前，高字节在后

### 飞控——>吊舱

| 序号 | 名称              | 范围值                                                       | 命令描述                       |
| :--- | :---------------- | :----------------------------------------------------------- | :----------------------------- |
| 1    | 同步码            | 0x7e                                                         |                                |
| 2    | 同步码            | 0x7e                                                         |                                |
| 3    | 命令模式          | 0x00:点选目标并跟踪模式（和第8-13位配合）<br>0x01:AI检测模式（不跟踪）<br>0x02:退出跟踪模式<br>0x03:AI检测并跟踪模式<br>0x06:波门增大（和第12,13位配合）<br>0x07:波门减小（和第12,13位配合）<br>0x08:目标检测模式（不跟踪）<br>0x09:目标检测并跟踪模式<br>0x0a:伺服角度随动（和第4-7位配合）<br>0x0b:伺服角速率随动（和第4-7位配合）<br>0x0c:搜索并AI检测模式（回字型）<br>0x0d:自检<br>0x0f:陀螺校正 | 上电默认：<br>0x02退出跟踪模式 |
| 4    | 偏航预置角/角速率 | int16: 低8位                                                 | ±1°=±100                       |
| 5    | 偏航预置角/角速率 | int16: 高8位                                                 | ±1°=±100                       |
| 6    | 俯仰预置角/角速率 | int16: 低8位                                                 | ±1°=±100                       |
| 7    | 俯仰预置角/角速率 | int16: 高8位                                                 | ±1°=±100                       |
| 8    | 方位跟踪点        | int16: 低8位（单位：像素）                                   | 可见：0-2592                   |
| 9    | 方位跟踪点        | int16: 高8位（单位：像素）                                   | 可见：0-2592                   |
| 10   | 俯仰跟踪点        | int16: 低8位（单位：像素）                                   | 可见：0-1944                   |
| 11   | 俯仰跟踪点        | int16: 高8位（单位：像素）                                   | 可见：0-1944                   |
| 12   | 目标宽度          | 0~255（单位：像素）                                          |                                |
| 13   | 目标高度          | 0~255（单位：像素）                                          |                                |
| 14   | 图像控制          | 0x00：默认（保持之前状态）                                   |                                |
| 15   | 图像模式          | 0x00：保持默认状态                                           |                                |
| 16   | 校验和            | 序号3-15的字节累加求和，然后取低8位                          |                                |
| 17   | 帧尾              | 0x5a                                                         |                                |

### 吊舱—>飞控

| 序号 | 名称                           | 范围值                                                       | 命令描述   |
| :--- | :----------------------------- | :----------------------------------------------------------- | :--------- |
| 1    | 同步码                         | 0x7f                                                         |            |
| 2    | 同步码                         | 0x7f                                                         |            |
| 3    | 命令模式                       | 0x00:点选目标并跟踪模式<br>0x01:AI检测模式（不跟踪）<br>0x02:退出跟踪模式<br>0x03:AI检测并跟踪模式<br>0x06:波门增大<br>0x07:波门减小<br>0x08:目标检测模式（不跟踪）<br>0x09:目标检测并跟踪模式<br>0x0a:伺服角度随动<br>0x0b:伺服角速率随动<br>0x0c:搜索并AI检测模式<br>0x0d:自检<br>0x0f:陀螺校正 |            |
| 4    | 跟踪状态/自检状态/陀螺校正状态 | 0x00:目标丢失状态<br>0x11:正在跟踪状态<br>0x22:目标搜索状态<br>0x33:记忆跟踪状态<br>0x0d:自检中<br>0xda:自检正常<br>0xdf:自检异常<br>0xf0:陀螺校正中<br>0xfa:陀螺校正正常<br>0xff:陀螺校正异常 |            |
| 5    | 偏航角偏差                     | int16:低8位                                                  | ±1°=±100   |
| 6    | 偏航角偏差                     | int16:高8位                                                  | ±1°=±100   |
| 7    | 俯仰角偏差                     | int16:低8位                                                  | ±1°=±100   |
| 8    | 俯仰角偏差                     | int16:高8位                                                  | ±1°=±100   |
| 9    | 跟踪目标宽度W                  | int16:低8位                                                  | 单位:像素  |
| 10   | 跟踪目标宽度W                  | int16:高8位                                                  | 单位:像素  |
| 11   | 跟踪目标高度H                  | int16: 低8位                                                 | 单位: 像素 |
| 12   | 跟踪目标高度H                  | int16: 高8位                                                 | 单位: 像素 |
| 13   | 偏航框架角                     | int16: 低8位                                                 | ±1°=±100   |
| 14   | 偏航框架角                     | int16: 高8位                                                 | ±1°=±100   |
| 15   | 俯仰框架角                     | int16: 低8位                                                 | ±1°=±100   |
| 16   | 俯仰框架角                     | int16: 高8位                                                 | ±1°=±100   |
| 17   | 偏航陀螺速度                   | int16: 低8位                                                 | ±1°/s=±100 |
| 18   | 偏航陀螺速度                   | int16: 高8位                                                 | ±1°/s=±100 |
| 19   | 俯仰陀螺速度                   | int16: 低8位                                                 | ±1°/s=±100 |
| 20   | 俯仰陀螺速度                   | int16: 高8位                                                 | ±1°/s=±100 |
| 21   | 偏航视线角速度                 | int16: 低8位                                                 | ±1°/s=±100 |
| 22   | 偏航视线角速度                 | int16: 高8位                                                 | ±1°/s=±100 |
| 23   | 俯仰视线角速度                 | int16: 低8位                                                 | ±1°/s=±100 |
| 24   | 俯仰视线角速度                 | int16: 高8位                                                 | ±1°/s=±100 |
| 25   | 图像模式                       | 0x00: 保持之前状态                                           |            |
| 26   | AI检测状态                     | 0x01: AI检测有目标<br>0x00: AI检测无目标<br>在命令模式为0x01以及0x03时有效 |            |
| 27   | 帧号                           | 0-255 循环<br>跟踪状态下有效                                 |            |
| 28   | 校验和                         | 序号3-27的字节累加求和，然后取低8位                          |            |
| 29   | 帧尾                           | 0x5e                                                         |            |

### 图像传输网络协议

* 产品IPV4地址：192.168.0.150
* 产品输出图像为h.264压缩视频，通过以太网进行传输，图像遵循RTSP协议。
* 视频播放地址为：`rtsp://192.168.0.150:8554/video1`

- 本型号产品ip地址改成`192.168.144.51`
- 播放地址`rtsp://192.168.144.51:8554/video1`
---

## 7 上位机软件操作说明

（1）根据引脚定义将产品串口与上位机连接好；
（2）按照引脚定义将产品的供电电源、网线连接好；
（3）将上位机的IP地址设置为：192.168.0.*（产品的IP地址为192.168.0.150，需要保证两者在同一网段）；
（4）对产品上电（DC28V，稳定时正常电流0.3A-0.5A）；
（5）在上位机“设备管理器”中查找信号处理板对应的串口设备，修改端口号为COM10（注意，仅使用上位机软件操作时需要修改）；
（6）在上位机（win10或win11操作系统）打开解压缩后的XYTS-app文件夹，双击XYTS.exe文件打开上位机软件；
![[assets/Pasted image 20261026144120.png]]
> **[图片：图7-1 上位机软件可执行文件]**

（7）双击XYTS.exe，在电脑端打开上位机软件，如下图所示：
![[assets/Pasted image 20261026144113.png]]
> **[图片：图7-2 上位机界面]**

（8）点击右侧按钮“AI检测”产品会检测视场内出现的目标并以红框标出（伺服不动），如下图所示：
![[assets/Pasted image 20261026144127.png]]
> **[图片：图7-3 AI检测]**

（9）点击右侧按钮“AI跟踪”产品会选择概率最高的一个目标进行自主跟踪，并以绿框标出（伺服转动），如下图所示：
![[assets/Pasted image 20261026144132.png]]
> **[图片：图7-4 AI跟踪]**

（10）点击右侧按钮“目标检测”产品会检测视场内出现的小目标并以红框标出（伺服不动），如下图所示：
![[assets/Pasted image 20261026144137.png]]
> **[图片：图7-5 目标检测]**

（11）点击右侧按钮“目标跟踪”产品会选择概率最高的一个小目标进行自主跟踪，并以绿框标出（伺服转动），如下图所示：
![[assets/Pasted image 20261026144142.png]]
> **[图片：图7-6 目标跟踪]**

（12）鼠标从目标左上角（图中1点）拖拽到目标右下角（图中2点），松开鼠标即可完成“框选目标跟踪”，如下图所示：
![[assets/Pasted image 20261026144148.png]]
> **[图片：图7-7 框选目标]**

（13）鼠标左键双击视场中的目标，产品即可完成“点选目标跟踪”，如下图所示：
![[assets/Pasted image 20261026144154.png]]
> **[图片：图7-8 点选目标]**

（14）在右侧“波门变值”一栏后输入目标框大小变化值，点击右侧按钮“波门增大”可以将目标框扩大输入值的大小，点击右侧按钮“波门减小”可以将目标框缩小输入值的大小，如下图所示：
![[assets/Pasted image 20261026144159.png]]
> **[图片：图7-9 目标框大小修改]**

（15）在右侧“偏航角”一栏后输入想要移动的方位角度值，在右侧“俯仰角”一栏后输入想要移动的俯仰角度值，点击右侧按钮“角度随动”可以将伺服移动到指定角度值，如下图所示：
![[assets/Pasted image 20261026144203.png]]
> **[图片：图7-10 角度随动]**

（16）通过按钮可上下左右进行伺服移动，停止移动点击“停”：
![[assets/Pasted image 20261026144216.png]]
> **[图片：图7-11 位置移动]**

（17）点击右侧按钮“位置归零”可以将伺服移动到零位，如下图所示：
![[assets/Pasted image 20261026144221.png]]
> **[图片：图7-12 位置归零]**





## 外接电气线1 引脚配置

- 1-4引脚，外接黄色网线
- 7-10引脚，外接一个RS-485/422转usb的线
- 11-12，15-16，外接两条电源线

如表所示：

| 节点号 | 插座信号       | 特性             | 信号来源 | 信号去向 |
| :-- | :--------- | :------------- | :--- | :--- |
| 1   | RJ45_TXD+  | 网络视频按照RTSP协议执行 | 小吊舱  | 数据链  |
| 2   | RJ45_TXD-  | 网络视频按照RTSP协议执行 | 小吊舱  | 数据链  |
| 3   | RJ45_RXD+  | 网络视频按照RTSP协议执行 | 数据链  | 小吊舱  |
| 4   | RJ45_RXD-  | 网络视频按照RTSP协议执行 | 数据链  | 小吊舱  |
| 5   | 悬空备用       |                |      |      |
| 6   | 悬空备用       |                |      |      |
| 7   | RS422_TXD+ | 0V~5V          | 小吊舱  | 计算机  |
| 8   | RS422_TXD- | 0V~5V          | 小吊舱  | 计算机  |
| 9   | RS422_RXD+ | 0V~5V          | 计算机  | 小吊舱  |
| 10  | RS422_RXD- | 0V~5V          | 计算机  | 小吊舱  |
| 11  | 28V        | 26V~30V        | 热电池  | 小吊舱  |
| 12  | 28V        | 26V~30V        | 热电池  | 小吊舱  |
| 13  | 悬空备用       |                |      |      |
| 14  | 悬空备用       |                |      |      |
| 15  | 28V_GND    | 0V             | 热电池  | 小吊舱  |
| 16  | 28V_GND    | 0V             | 热电池  | 小吊舱  |
| 17  | 悬空备用       |                |      |      |
| 18  | 悬空备用       |                |      |      |
| 19  | JTag_DIO   | 3.3V           | 测试设备 |      |
| 20  | JTag_CLK   | 3.3V           | 测试设备 |      |
| 21  | JTag_GND   | 0V             | 测试设备 |      |



# MobaXterm软件使用指南

1.     安装MobaXterm

解压文件内的MobaXterm_Installer_v12.3.zip，双击MobaXterm_installer_12.3.msi进行安装

![](data:image/png;base64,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Lp2v126l0pSUWpN899bNXtbTVkmlXr3Xh++R5fN8gMiyf3hjio9H0OK+0u2nvJpnyoMaq5AUZq9btNcaRe7rFbYsjBERcFuP51Y0KN4tEtEkRkdUwVYYI5ralRU5QU9Vyvv3/rcyqVXCM3DR8y/L+tjJubI3/iu4h8544/IUuFONw9Kgk0loNdXT7a5ljt5497Ddk4HatWGGQeLLmUxsIjbqA+OCfTNE0Mh8WW0ojYxC3YF8cA+mah0Iy95rXn/C/wCRSryT5U9OT8bfmUvsS6N4hsktXk8q4yGVmz0rpKx9Thlk13S5EjZkRm3MBwv1rYrrw0OSU4pWV9PuRy4mbnGEm7u2v3sKKKK6jlCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigCK5/49Jv+ubfyr502L6mvou55tZv+ubfyr5++xj/npQB9DUUUUAFGaKKACjNFFABRk+tFFABRk+tFFABRmiigAyfWiiigAooooAKMmiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAIrj/j1m/3G/lXgf2dv+eg/KvfLn/j1m/65t/Kvnzz5vb8qAPoiiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAiuf8Aj0m/65t/KvnX7S/tX0Vc82s3+438q8C+ywf8/UH5UAfQVFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQBFc/8AHpN/1zb+VfPH2WL++tfQ9z/x6zf9c2/lXzz56/3aAPouiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAiuf+PSb/rm38q+dcf7H619FXX/AB6Tf9c2/lXznvf+5+tAH0jRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUARXX/HpN/wBc2/lXzltX+9+tfRt1/wAek3/XNv5V84+R7j86TA+k6KKKYBRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQBFdf8AHpN/1zb+VfOH2lP+ef619H3X/HnP/wBc2/ka+bOPSgD6YooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAIrr/jzn/65t/I182YavpO6/485/8Arm38jXzbv96TGfS9FFFMQUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFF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)

2.     连接MobaXterm

双击MobaXterm后，选择左上角Session ,后选择ssh，输入ip地址和用户名，如图：

![[assets/Pasted image 20261028163501.png]]

最后双击左栏地址链接板卡

连接成功后点击左下按钮，会在左栏看见板卡内的各个文件

![[assets/Pasted image 20261028163433.png]]

3.     跟新板卡文件

进入板卡后输入以下，命令：

cd /root/work/Demo/vis

rm mpi_enc_test run.sh

将文件夹中的mpi_enc_test run.sh两个文件拖入左栏板卡内，最后执行chmod 777 *赋权限

4.     修改板卡ip

使用命令 vi /etc/profile 打开改文件，将最后一行的ip：192.168.0.150 改为对应的ip：192.168.144.51即可。

vi编辑器使用命令：

i 是编辑

esc 退出编辑

:wq 保存编辑

5.reboot重启板卡，程序推流地址修改为 rtsp://192.168.144.51:8554/video1













# 边缘计算

如何让算法在硬件上跑？

1. **编译与转换**：对于RK3588J 2.0来说，要用瑞芯微官方的工具（RKNN-Toolkit），把你用 PyTorch 写的模型，翻译成 NPU 能听懂的机器指令（`.rknn` 格式）。
2. **底层驱动**：板子上跑的 Linux 系统，需要通过特定的驱动程序，把你的算法产生的“寻找目标”指令，变成底层的电信号。比如，驱动 MIPI 摄像头把光变成数字图像，驱动 UART 串口把坐标发给伺服电机。
3. **资源调度**：你要在板子上分配内存，处理多线程。比如：一边阻塞读取视频流，一边推理，一边串口发送，还要控制发热降频。   

这就是所谓的**边缘计算（Edge Computing）**，全世界的工程师都在死磕这个方向。




# 算法更新方案

- 在你现在的电脑上（通过 RTSP 拉流），跑一个无人机检测模型（比如用 YOLOv8 训练一个无人机数据集，或者直接用现成的开源权重）。
    
- 用 Python 的 `pyserial` 把识别出的坐标打包成 `0x00` 模式（跟踪模式）发送给吊舱。
    
- 看着吊舱跟着你算法画出的框转动

- 把算法塞进吊舱里，那你可以提议：**“去买小眼探索官方支持可替换算法的版本”**，或者**找原厂花钱定制**。专业的事交给原厂。