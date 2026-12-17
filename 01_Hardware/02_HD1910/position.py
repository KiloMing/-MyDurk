"""HD1910 离线演算。只计算数字，不打开串口。"""
from math import isfinite

COUNTS = 4096


def validate(zero, direction):
    if not 0 <= zero < COUNTS or direction not in (-1, 1):
        raise ValueError("请核对零位和方向")


def to_raw(deg, zero, direction):
    validate(zero, direction)
    if not isfinite(deg):
        raise ValueError("角度必须有限")
    value = zero + direction * deg * COUNTS / 360
    if not 0 <= value < COUNTS:
        raise ValueError("超出演示用单圈范围")
    raw = int(value + 0.5)
    if raw >= COUNTS:
        raise ValueError("取整后超出范围")
    return raw


def to_degrees(raw, zero, direction):
    validate(zero, direction)
    if not 0 <= raw < COUNTS:
        raise ValueError("反馈超出单圈范围")
    return direction * (raw - zero) * 360 / COUNTS


if __name__ == "__main__":
    zero, direction = 2048, 1
    target, feedback = 22.5, 2272
    goal = to_raw(target, zero, direction)
    measured = to_degrees(feedback, zero, direction)
    print(f"目标计数 {goal} | 小端字节 {goal.to_bytes(2, 'little').hex(' ').upper()}")
    print(f"反馈角度 {measured:.4f}° | 误差 {target - measured:+.4f}°")
    print(f"方向反转后的目标计数 {to_raw(target, zero, -direction)}")
