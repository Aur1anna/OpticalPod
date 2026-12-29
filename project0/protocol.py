import struct

def create_track_command(cx, cy, w, h):
    """
    生成 0x00 点选目标并跟踪模式的 17 字节指令
    cx, cy: 目标中心点像素坐标 (int)
    w, h: 目标宽度和高度像素 (int)
    """
    # 物理约束：协议中宽高各占 1 字节 (0~255)
    w = min(255, max(0, int(w)))
    h = min(255, max(0, int(h)))
    
    frame = bytearray()
    frame.extend([0x7E, 0x7E])          # 1-2: 同步码
    frame.append(0x00)                  # 3: 命令模式 (点选目标并跟踪)
    
    # 4-7: 偏航/俯仰预置角，在像素跟踪模式下通常填 0
    frame.extend(struct.pack('<h', 0))  # 4-5: 偏航
    frame.extend(struct.pack('<h', 0))  # 6-7: 俯仰
    
    # 8-9: 方位跟踪点 (int16, 小端序)
    frame.extend(struct.pack('<h', int(cx)))
    # 10-11: 俯仰跟踪点 (int16, 小端序)
    frame.extend(struct.pack('<h', int(cy)))
    
    frame.append(w)                     # 12: 目标宽度
    frame.append(h)                     # 13: 目标高度
    frame.append(0x00)                  # 14: 图像控制
    frame.append(0x00)                  # 15: 图像模式
    
    # 16: 校验和 (序号 3-15 字节累加，取低 8 位)
    # 注意：frame的索引 2~14 对应序号 3~15
    checksum = sum(frame[2:15]) & 0xFF
    frame.append(checksum)
    
    frame.append(0x5A)                  # 17: 帧尾
    
    return frame

def create_exit_command():
    """
    生成 0x02 退出跟踪模式指令，用于目标丢失时停止伺服
    """
    frame = bytearray()
    frame.extend([0x7E, 0x7E, 0x02])
    frame.extend([0x00] * 12)           # 填充至第15位
    checksum = sum(frame[2:15]) & 0xFF
    frame.extend([checksum, 0x5A])
    return frame