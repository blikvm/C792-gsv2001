# C792 · MS8006 SWD programming

[中文接线与烧录说明](https://blikvm.com/zh-CN/docs/device-guides/C792/#flash) · [SEGGER downloads](https://www.segger.com/downloads/jlink/) · [J-Flash manual](https://kb.segger.com/J-Flash)

This repository prepares a local Windows J-Flash folder for the MS8006 controlling the GSV2001 on C792. It does not program the TC358743. No firmware, SEGGER software or vendor flash loader is distributed here.

## Prepare the tools / 准备工具

Use a J-Link with J-Flash programming support and its USB driver. The supplied C792 project targets the HW32L003F8 profile (SWD, 64 KiB) in the matching J-Flash 6.40 package. Obtain the compatible HW32L003F8.FLM and board-specific firmware from your supplier. Stock SEGGER software alone may lack this loader. Contact info@blicube.com with your board revision if necessary.

在 Windows 上安装 J-Link USB 驱动。使用有 J-Flash 编程授权的探头，准备匹配的 J-Flash 6.40 工具目录及 HW32L003F8.FLM。解压仓库，在仓库根目录执行以下命令，将示例路径换成实际路径。

```powershell
py -3 prepare.py "C:\Tools\JLink-Flash" --loader "C:\Tools\HW32L003F8.FLM"
```

The source folder must contain JFlash.exe, JLinkARM.dll and Doc/LicenseIncGUI.txt. Omit --loader if Devices/HW32/HW32L003F8.FLM already exists there. The script checks the loader hash and prepares a **new** C792-JFlash directory. It never writes to a board or modifies installed software. Only copy files as allowed by their licenses.

也可手动准备独立工作目录。保留配套程序、DLL、许可文件和 Devices/HW32/HW32L003F8.FLM，在该目录放入本仓库的 C792.jflash 和 JLinkDevices.xml。请勿覆盖原安装目录中的设备库。

## H1 / 接线

With power off, locate H1 next to VIDEO-IN. Count from the square pad.
断电后找到 VIDEO-IN 旁的 H1，从方形焊盘开始编号。

| H1 | J-Link |
|---|---|
| 1 SWDCLK | SWCLK |
| 2 SWDIO | SWDIO |
| 3 NRST | nRESET |
| 4 GND | GND |

H1 has no power or VTref pin. Use the dedicated 5 V input. Never connect 5 V to H1. Confirm the correct target [VTref](https://kb.segger.com/VTref) connection or adapter for your board before powering it.
H1 没有供电或参考电压脚。确认探头所需参考电压的接法后，通过模块独立 5 V 接口供电。严禁将 5 V 接入 H1。

## Program / 写入

1. Open C792.jflash in JFlash.exe. Check SWD, HW32L003F8 and 64 KiB. Select **Target → Connect**. Back up the original Flash before erasing. 先备份并确认可恢复。如连接失败或提示解锁，请停止。
2. **File → Open data file**. Use a matching full 64 KiB BIN at 0x00000000 or the addresses in the Intel HEX. 核对板号、镜像及地址。
3. **Target → Auto (F7)** in the matching package erases, programs and verifies. Keep power connected. 写入期间请勿断电，确认校验成功。
4. Disconnect the session, power down, remove the probe and power up. Check HDMI loop-out, CSI capture and audio. 断电拆线后重新上电，验证视频和音频。

The preparation script has been tested with the supplied file set. Windows execution and physical programming still require verification. The MIT license covers prepare.py only. Third-party components retain their own terms.
