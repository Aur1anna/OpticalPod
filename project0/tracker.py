import cv2
import numpy as np

class ColorTracker:
    def __init__(self, lower_hsv, upper_hsv, min_area, dead_zone, alpha):
        self.lower_hsv = np.array(lower_hsv)
        self.upper_hsv = np.array(upper_hsv)
        self.min_area = min_area
        self.dead_zone = dead_zone
        self.alpha = alpha
        
        self.last_cx = None
        self.last_cy = None

    def track(self, frame):
        """
        返回平滑后的目标中心点 (cx, cy, w, h)，若无目标则返回 None
        """
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, self.lower_hsv, self.upper_hsv)
        
        # 形态学操作去除噪点
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.erode(mask, kernel, iterations=1)
        mask = cv2.dilate(mask, kernel, iterations=2)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return None

        # 找到最大的轮廓
        largest_contour = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(largest_contour)
        
        if area < self.min_area:
            return None

        x, y, w, h = cv2.boundingRect(largest_contour)
        cx, cy = x + w // 2, y + h // 2

        # 1. 平滑滤波
        if self.last_cx is None:
            smooth_cx, smooth_cy = cx, cy
        else:
            smooth_cx = int(self.alpha * cx + (1 - self.alpha) * self.last_cx)
            smooth_cy = int(self.alpha * cy + (1 - self.alpha) * self.last_cy)

        # 2. 死区控制 (如果移动小于阈值，则返回上次的坐标，不更新发送)
        if self.last_cx is not None:
            if abs(smooth_cx - self.last_cx) <= self.dead_zone and abs(smooth_cy - self.last_cy) <= self.dead_zone:
                return (self.last_cx, self.last_cy, w, h, x, y) # 返回旧坐标让画面显示，但外部逻辑判断是否发送

        self.last_cx, self.last_cy = smooth_cx, smooth_cy
        return (smooth_cx, smooth_cy, w, h, x, y)