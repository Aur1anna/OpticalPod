import cv2
import threading
import queue
import time

class RTSPCapture:
    def __init__(self, rtsp_url):
        self.cap = cv2.VideoCapture(rtsp_url, cv2.CAP_FFMPEG)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        
        # 使用队列，最大长度为 1。保证永远只拿最新帧
        self.frame_queue = queue.Queue(maxsize=1)
        self.running = True
        
        self.thread = threading.Thread(target=self._update, daemon=True)
        self.thread.start()

    def _update(self):
        while self.running:
            ret, frame = self.cap.read()
            if ret:
                # 如果队列满了，说明上一帧还没被处理，丢弃旧帧，放入新帧
                if self.frame_queue.full():
                    try:
                        self.frame_queue.get_nowait()
                    except queue.Empty:
                        pass
                self.frame_queue.put(frame)
            else:
                print("视频流断开...")
                time.sleep(1)

    def get_frame(self):
        """阻塞等待获取最新帧"""
        try:
            return self.frame_queue.get(timeout=1.0)
        except queue.Empty:
            return None

    def release(self):
        self.running = False
        self.cap.release()