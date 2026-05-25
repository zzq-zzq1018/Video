import cv2
import subprocess
import numpy as np
from ultralytics import YOLO

# 流地址（和你的完全一致）
rtsp_url = "rtsp://127.0.0.1:5544/input"

# 加载YOLO模型
model = YOLO("yolov8n.pt")

# 启动FFmpeg拉流
ffmpeg_cmd = [
    "ffmpeg",
    "-i", rtsp_url,
    "-f", "rawvideo",
    "-pix_fmt", "bgr24",
    "-s", "1280x720",  # 这里改成你实际视频的分辨率
    "-"
]
process = subprocess.Popen(ffmpeg_cmd, stdout=subprocess.PIPE, bufsize=10**8)

print("🚀 开始检测，按 'q' 退出...")
frame_size = 1280 * 720 * 3  # 分辨率要和上面一致

try:
    while True:
        # 从FFmpeg读取一帧
        raw_frame = process.stdout.read(frame_size)
        if len(raw_frame) != frame_size:
            print("❌ 流断开")
            break

        # 转成OpenCV格式
        frame = np.frombuffer(raw_frame, np.uint8).reshape((720, 1280, 3))

        # YOLO检测
        results = model.predict(frame, conf=0.5, verbose=False)
        frame = results[0].plot()

        # 显示画面
        cv2.imshow("YOLO 检测中", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    process.terminate()
    cv2.destroyAllWindows()
    print("✅ 程序结束")