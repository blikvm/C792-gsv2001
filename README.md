# C792 · MS8006 SWD programming

[English guide](https://blikvm.com/docs/device-guides/C792/#flash) · [中文接线与烧录说明](https://blikvm.com/zh-CN/docs/device-guides/C792/#flash) · [SEGGER downloads](https://www.segger.com/downloads/jlink/) · [J-Flash manual](https://kb.segger.com/J-Flash)

This repository prepares a local Windows J-Flash folder for the MS8006 controlling the GSV2001 on C792. It does not program the TC358743. No firmware, SEGGER software or vendor flash loader is distributed here.

## Prepare the tools / 准备工具

1. [Download the C792 project](https://github.com/blikvm/C792-gsv2001/archive/refs/heads/main.zip) and extract it. Obtain a firmware image for your board revision separately.
2. Install the Windows [SEGGER J-Link software and USB drivers](https://www.segger.com/downloads/jlink/). Programming requires a [J-Flash license](https://kb.segger.com/J-Flash). The project targets version 6.40. Other versions remain unverified.
3. Open the [third-party XMC 1.0.7 device pack](https://github.com/Z1R343L-D77/CX32L003-HAL-SPL/blob/f8dabc3b529094127ab76cfd43589d8361b70cc5/keil_CX32L003_pack/XMC.CX32L003_DFP.1.0.7.pack) on GitHub and click **Download raw file**. Open the `.pack` archive with 7-Zip. Extract `Flash/CX32L003F8.FLM` to the project root. Choose **F8 (64 KiB)** and keep its original filename.
4. Open PowerShell in the project root and run the following command with Python 3. Replace the sample path with the folder containing `JFlash.exe`, `JLinkARM.dll` and `Doc/LicenseIncGUI.txt`.

```powershell
py -3 prepare.py "C:\Tools\JLink-Flash" --loader ".\CX32L003F8.FLM"
```

The script checks the loader's SHA-256 and copies it as `HW32L003F8.FLM` into a new `C792-JFlash` directory. It does not write to the board. If files are missing or verification fails, see the [project README](https://github.com/blikvm/C792-gsv2001) or contact [BliCube](mailto:info@blicube.com) with your board revision.

1. 下载并解压 [C792 烧录工程（GitHub ZIP）](https://github.com/blikvm/C792-gsv2001/archive/refs/heads/main.zip)。工程内含设备配置和准备脚本，固件镜像需另行获取。
2. 从 [SEGGER 官网](https://www.segger.com/downloads/jlink/) 获取 Windows 版 J-Link 软件包，安装 J-Flash 和 USB 驱动。实际写入需要 [J-Flash 编程授权](https://kb.segger.com/J-Flash)。本工程按 6.40 版准备，其他版本尚未验证。
3. 从 [第三方 GitHub 仓库下载 XMC 1.0.7 设备包](https://github.com/Z1R343L-D77/CX32L003-HAL-SPL/blob/f8dabc3b529094127ab76cfd43589d8361b70cc5/keil_CX32L003_pack/XMC.CX32L003_DFP.1.0.7.pack)。在文件页点击 **Download raw file**，使用 7-Zip 打开 `.pack`，将 `Flash/CX32L003F8.FLM` 解压至 C792 工程根目录。请选择 **F8（64 KiB）**，无需手动改名。
4. 在工程根目录打开 PowerShell，使用 Python 3 运行以下命令。将示例路径替换为实际包含 `JFlash.exe` 的配套软件目录。

```powershell
py -3 prepare.py "C:\Tools\JLink-Flash" --loader ".\CX32L003F8.FLM"
```

源目录应包含 `JFlash.exe`、`JLinkARM.dll` 和 `Doc/LicenseIncGUI.txt`。脚本会核对烧录算法的 SHA-256，校验通过后将其按工程要求命名为 `HW32L003F8.FLM`，并生成独立的 `C792-JFlash` 目录。该步骤不会写入板卡。若缺少依赖或校验失败，请查看 [工程说明](https://github.com/blikvm/C792-gsv2001) 或提供板号并联系 [BliCube](mailto:info@blicube.com)。

Expected F8 loader SHA-256 / F8 烧录算法校验值

```text
9c1160c98c35ec51fb1ed6fa395b15b85894f90cc83f172de5aa0bedb64ee59a
```

Use the original licensed software directory as input. Never replace its device database. Do not substitute the F6 loader or bypass the hash check.

请保留原安装目录的设备库。不要使用 F6 算法或跳过校验。脚本只准备本地工作目录，第三方软件仍受各自许可约束。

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
