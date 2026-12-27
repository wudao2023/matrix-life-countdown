# 生命倒计时 · Matrix

黑客帝国风格的绿色数字雨（Canvas）+ 实时寿命倒计时。可以当 Windows 屏保、独立全屏窗口，也可以导出循环动图。

## 直接打开

双击 `matrix_live.html` 用浏览器打开就能跑，数字雨和倒计时都是实时的：

- 按 `F11` 全屏
- 双击页面隐藏／显示中间的倒计时面板，只看纯数字雨

## 屏保版

`screensaver.py` 是 Windows 屏保主程序：接收 `/s`（启动）、`/c`（配置）、`/p`（预览）参数，启动时用 Edge `--app` 全屏打开内嵌的 `matrix_live.html`，并用 Windows Job Object（`KILL_ON_JOB_CLOSE`）绑定 Edge 进程，屏保退出时自动清掉浏览器，不留全屏窗口。

用 `生命倒计时-Matrix-屏保.spec` 打包出 `.scr` 后，在 Windows 屏保设置里选中即可；或用注册表 `HKCU\Control Panel\Desktop` 的 `SCRNSAVE.EXE` 指向该 `.scr` 文件。

`launcher.py` + `生命倒计时-Matrix-实时版.spec` 对应独立全屏 exe 版本，双击直接开，不走屏保机制。

## 配置倒计时

有两处配置，注意别改混：

- `matrix_live.html`：顶部 `BIRTH` / `TARGET` 两个常量，默认 `1983-10-10` 出生、`2063-10-10`（80 岁）目标。独立 HTML 和打包进 exe/scr 的页面都读这里。
- 屏保运行时配置：`%APPDATA%\MatrixLife80\life_config.json`，含 `age` 和 `target_date`，由屏保外部的配套逻辑读取（例如当前系统配置为 `target_date: 2063-12-21`）。

两处日期目前并不强制同步，改的时候以实际使用的版本为准。

## 打包

需要 Windows、Python 3.13、PyInstaller 和 Edge 浏览器：

```bash
pyinstaller 生命倒计时-Matrix-屏保.spec
pyinstaller 生命倒计时-Matrix-实时版.spec
```

`build_gif.py`、`capture.py`、`durations.json` 是早期制作 10 秒循环 GIF 的辅助脚本：用无头浏览器渲染 60 帧再合成动图，日常使用不需要。

## 文件说明

| 文件 | 用途 |
|---|---|
| `matrix_live.html` | 实时版页面（数字雨 + 倒计时 + 进度条） |
| `screensaver.py` | Windows `.scr` 屏保逻辑 |
| `launcher.py` | 实时版 exe 启动逻辑 |
| `生命倒计时-Matrix-屏保.spec` | 屏保 PyInstaller 配置 |
| `生命倒计时-Matrix-实时版.spec` | 实时版 PyInstaller 配置 |
| `build_gif.py` / `capture.py` / `durations.json` | GIF 导出辅助脚本 |

## 已知限制

- 屏保和实时版依赖本机 Microsoft Edge，且用 `%LOCALAPPDATA%\LifeCountdownMatrix\screensaver-profile` 作为独立浏览器配置目录。
- 早期 `Popen._thread_handle` 在 Python 3.13 上会报错，现已改为直接 `Popen` + Job Object 绑定；不要用旧版 Python 逻辑覆盖 `screensaver.py`。
