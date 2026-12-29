import cv2
import serial
import time
import yaml
import sys

from capture import RTSPCapture
from tracker import ColorTracker
from protocol import create_track_command, create_exit_command
from kalman_tracker import KalmanTracker

def load_config(path="config.yaml"):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

class MetricsCounter:
    # ... (保持原样，无需修改) ...
    def __init__(self):
        self.last_time = time.time()
        self.cap_count = 0
        self.proc_count = 0
        self.send_count = 0
        self.cap_fps = 0.0
        self.proc_fps = 0.0
        self.send_hz = 0.0
    def tick_capture(self): self.cap_count += 1
    def tick_process(self): self.proc_count += 1
    def tick_send(self): self.send_count += 1
    def update(self):
        now = time.time()
        dt = now - self.last_time
        if dt >= 1.0:
            self.cap_fps = self.cap_count / dt
            self.proc_fps = self.proc_count / dt
            self.send_hz = self.send_count / dt
            self.cap_count = self.proc_count = self.send_count = 0
            self.last_time = now
            return True
        return False

def main():
    cfg = load_config()
    
    # --- 动态换算 ---
    tx_freq = cfg['control'].get('tx_frequency_hz', 20)
    send_interval = 1.0 / tx_freq
    predict_timeout = cfg['control'].get('lost_predict_timeout_s', 1.0)
    
    try:
        ser = serial.Serial(cfg['serial']['port'], cfg['serial']['baudrate'], timeout=0.05)
        print(f"串口 {cfg['serial']['port']} 已打开")
    except Exception as e:
        print(f"串口打开失败: {e}")
        return

    cap = RTSPCapture(cfg['camera']['rtsp_url'])
    tracker = ColorTracker(
        cfg['tracker']['lower_hsv'], 
        cfg['tracker']['upper_hsv'],
        cfg['tracker']['min_area'],
        cfg['tracker']['dead_zone'],
        cfg['tracker']['alpha']
    )
    
    kf = KalmanTracker() if cfg['control'].get('enable_kalman', True) else None
    scale = cfg['tracker'].get('resize_scale', 1.0)

    last_send_time = 0.0
    last_seen_time = 0.0  # 记录最后一次看到真实目标的时间
    is_tracking_real = False
    
    # 保存最后一次目标的宽高
    last_w, last_h = 50, 50

    metrics = MetricsCounter()
    print(f"开始运行，发送频率: {tx_freq}Hz (间隔 {send_interval*1000:.1f}ms)，预测超时: {predict_timeout}s\n")

    try:
        while True:
            time.sleep(0.02)
            frame = cap.get_frame()
            if frame is None:
                continue
                
            metrics.tick_capture()
            current_time = time.time()
            
            small_frame = cv2.resize(frame, (0, 0), fx=scale, fy=scale)
            result = tracker.track(small_frame)
            metrics.tick_process()
            
            target_x, target_y = None, None
            track_status = "LOST"

            # --- 逻辑判断 ---
            if result is not None:
                is_tracking_real = True
                last_seen_time = current_time  # 刷新最后看到的时间
                
                cx, cy, w, h, x, y = result
                real_cx, real_cy = int(cx / scale), int(cy / scale)
                last_w, last_h = int(w / scale), int(h / scale)
                
                if kf:
                    real_cx, real_cy = kf.update(real_cx, real_cy)
                
                target_x, target_y = real_cx, real_cy
                track_status = "TRACKING"
                
                # 画面绘制绿色框
                cv2.rectangle(frame, (int(x/scale), int(y/scale)), 
                              (int((x+w)/scale), int((y+h)/scale)), (0, 255, 0), 2)

            else:
                # 视觉丢失，判断是否在允许的预测时间内
                time_since_lost = current_time - last_seen_time
                
                if is_tracking_real and kf and time_since_lost <= predict_timeout:
                    pred = kf.predict_only()
                    if pred:
                        target_x, target_y = pred
                        track_status = f"PREDICT({time_since_lost:.1f}s)"
                        # 画面绘制红色预测框
                        cv2.circle(frame, (target_x, target_y), 30, (0, 0, 255), 2)
                else:
                    # 彻底丢失超时
                    if is_tracking_real:
                        print(f"[{current_time:.1f}] 目标彻底丢失(超时{time_since_lost:.1f}s)，发送退出指令")
                        ser.write(create_exit_command())
                        is_tracking_real = False
                        if kf: kf.is_initialized = False

            # --- 发送控制 ---
            if target_x is not None and (current_time - last_send_time >= send_interval):
                # 如果在预测状态，沿用最后一次的宽高
                cmd_bytes = create_track_command(target_x, target_y, last_w, last_h)
                ser.write(cmd_bytes)
                metrics.tick_send()
                last_send_time = current_time

            # --- UI 渲染 ---
            h_img, w_img = frame.shape[:2]
            center_x, center_y = w_img // 2, h_img // 2
            cv2.line(frame, (center_x - 20, center_y), (center_x + 20, center_y), (0, 255, 0), 2)
            cv2.line(frame, (center_x, center_y - 20), (center_x, center_y + 20), (0, 255, 0), 2)
            cv2.imshow("TS-EOP65 Pod Tracker", frame)

            if metrics.update():
                pos_str = f"({target_x:4d},{target_y:4d})" if target_x is not None else "( ---, ---)"
                status_line = (
                    f"[System] Capture: {metrics.cap_fps:4.1f} FPS | "
                    f"Process: {metrics.proc_fps:4.1f} FPS | "
                    f"TX: {metrics.send_hz:4.1f} Hz | "
                    f"Status: {track_status:14s} | "
                    f"Pos: {pos_str} "
                )
                sys.stdout.write(f"\r{status_line}")
                sys.stdout.flush()

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\n\n手动中断")
    finally:
        cap.release()
        ser.close()
        cv2.destroyAllWindows()
        print("\n资源已释放。")

if __name__ == "__main__":
    main()