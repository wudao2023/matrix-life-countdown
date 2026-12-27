# 生命倒计时 · Matrix

绿色数字雨（Canvas）+ 实时寿命倒计时，可做成屏保、独立全屏窗口或动图。

## 文件说明

- `matrix_live.html`：实时版页面，双击用浏览器打开即可。按 F11 全屏，双击隐藏中间面板看纯数字雨。
- `screensaver.py`：Windows 屏保逻辑，处理 `/s` `/c` `/p` 参数，启动 Edge `--app` 全屏打开内嵌 HTML，并用 Job Object 保证屏保退出时清掉浏览器进程。
- `launcher.py`：实时版 exe 启动逻辑。
- `生命倒计时-Matrix-屏保.spec` / `生命倒计时-Matrix-实时版.spec`：PyInstaller 打包配置。
- `build_gif.py` / `capture.py` / `durations.json`：渲染 60 帧合成循环 GIF 的辅助脚本。

## 配置

出生日期和目标日期写在 `matrix_live.html` 顶部 `BIRTH` / `TARGET` 常量里；屏保版运行时读 `%APPDATA%\MatrixLife80\life_config.json`（`age`、`target_date`）。

## 打包

```bash
pyinstaller 生命倒计时-Matrix-屏保.spec
pyinstaller 生命倒计时-Matrix-实时版.spec
```
