# YOLOv8 RTSP 实时目标检测

基于 YOLOv8 和 FFmpeg 的 RTSP 视频流实时目标检测工具。通过 FFmpeg 拉取 RTSP 流，使用 Ultralytics YOLOv8 模型进行目标检测，并实时显示检测结果。

## 功能特性

- 支持 RTSP 视频流输入
- 使用 YOLOv8 进行目标检测（默认使用 `yolov8n.pt` 轻量模型）
- 实时显示带检测框和类别的画面
- 按 `q` 键安全退出

## 环境要求

- Python 3.8+
- FFmpeg（已安装并添加到系统 PATH）
- 支持 OpenCV 显示的图形界面（Linux 需要 `X11`，Windows/macOS 直接支持）

## 安装步骤

### 1. 安装 FFmpeg

- **Windows**：下载 [FFmpeg](https://ffmpeg.org/download.html) 并将 `bin` 目录添加到系统环境变量。
- **macOS**：`brew install ffmpeg`
- **Ubuntu/Debian**：`sudo apt install ffmpeg`

验证安装：
```bash
ffmpeg -version
2. 克隆或创建项目文件
将提供的 Python 脚本保存为 rtsp_yolo.py。

3. 安装 Python 依赖
bash
pip install opencv-python numpy ultralytics
使用方法
修改 RTSP 地址
将脚本中的 rtsp_url 变量改为你的实际 RTSP 流地址：

python
rtsp_url = "rtsp://your_ip:port/stream"
调整分辨率
确保 ffmpeg_cmd 中的 -s 1280x720 和 frame_size 计算、reshape 中的尺寸与实际视频流分辨率一致。如果分辨率不同，请相应修改（例如 1920x1080）。

运行脚本

bash
python rtsp_yolo.py
退出程序
在显示窗口中按下键盘的 q 键。

参数说明
变量/参数	说明
rtsp_url	RTSP 流地址
model	YOLO 模型文件路径，默认 yolov8n.pt（首次运行会自动下载）
conf	检测置信度阈值，脚本中设为 0.5，可在 model.predict 中调整
ffmpeg_cmd 中的 -s	输出图像的宽度×高度，必须与视频源实际分辨率一致
frame_size	一帧原始数据字节数，计算公式：宽度 × 高度 × 3
常见问题
1. 报错 ❌ 流断开
检查 RTSP 地址是否正确

确认 RTSP 服务已启动且可访问

尝试用 VLC 等播放器测试同一地址

2. 显示画面卡顿或延迟
降低分辨率（例如 640x360）

减小 frame_size 和 reshape 中的尺寸

使用更小的模型（如 yolov8nano）

3. 找不到 FFmpeg
确认 FFmpeg 已安装且 ffmpeg 命令可在终端直接运行

在脚本中使用 FFmpeg 绝对路径，如 "C:\ffmpeg\bin\ffmpeg.exe"

4. Linux 下无法显示窗口
确保有图形界面，或使用 X11 转发

若在无头环境运行，可注释掉 cv2.imshow 相关代码，只保存检测结果

注意事项
本脚本未加入断线重连机制，若流中断需要手动重启

默认使用 CPU 推理，如需 GPU 加速，请安装 CUDA 版 PyTorch 并设置 model.to('cuda')

按 q 退出时，确保窗口处于激活状态

许可证
本项目仅供学习研究使用。YOLOv8 模型遵循 AGPL-3.0 协议，请合理使用。

致谢
Ultralytics YOLOv8

OpenCV

FFmpeg
