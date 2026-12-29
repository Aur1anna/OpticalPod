import numpy as np
from filterpy.kalman import KalmanFilter

class KalmanTracker:
    def __init__(self):
        # 状态变量: [x, y, vx, vy] (位置和速度)
        self.kf = KalmanFilter(dim_x=4, dim_z=2)
        
        # 状态转移矩阵 (假设匀速运动)
        self.kf.F = np.array([[1, 0, 1, 0],
                              [0, 1, 0, 1],
                              [0, 0, 1, 0],
                              [0, 0, 0, 1]])
                              
        # 观测矩阵 (我们只测量位置 x, y)
        self.kf.H = np.array([[1, 0, 0, 0],
                              [0, 1, 0, 0]])
                              
        # 测量噪声协方差 (值越大，越不相信视觉测量结果)
        self.kf.R = np.eye(2) * 5.0
        
        # 过程噪声协方差 (值越大，越允许目标突然加速)
        self.kf.Q = np.eye(4) * 0.1
        
        # 初始状态协方差
        self.kf.P *= 1000.0
        
        self.is_initialized = False

    def update(self, cx, cy):
        """视觉检测到目标时调用"""
        if not self.is_initialized:
            self.kf.x = np.array([cx, cy, 0, 0], dtype=float)
            self.is_initialized = True
        else:
            self.kf.predict()
            self.kf.update([cx, cy])
        
        return int(self.kf.x[0]), int(self.kf.x[1])

    def predict_only(self):
        """目标丢失时调用，仅根据速度推算下一帧位置"""
        if not self.is_initialized:
            return None
        self.kf.predict()
        return int(self.kf.x[0]), int(self.kf.x[1])