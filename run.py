#!/usr/bin/env python3
"""快速运行单个演示"""
import io, sys

# Windows 控制台 UTF-8 支持
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

import time
import random
from tqdm import tqdm, trange
from tqdm.contrib.concurrent import thread_map


def demo_basic():
    """基础进度条"""
    print("\n[1] 基础进度条:")
    for i in tqdm(range(80), desc="基础循环", colour="green"):
        time.sleep(0.02)


def demo_colors():
    """彩色进度条"""
    print("\n[3] 彩色进度条:")
    for color in ["red", "green", "blue", "yellow", "magenta", "cyan"]:
        for _ in tqdm(range(25), desc=f"  {color}", colour=color):
            time.sleep(0.02)


def demo_download():
    """模拟下载"""
    print("\n[6] 模拟下载:")
    size = 30 * 1024 * 1024
    with tqdm(total=size, unit="B", unit_scale=True, unit_divisor=1024,
              desc="下载", colour="green") as pbar:
        d = 0
        while d < size:
            time.sleep(random.uniform(0.01, 0.03))
            c = min(512*1024, size - d)
            pbar.update(c)
            d += c


def demo_nested():
    """嵌套进度"""
    print("\n[5] 嵌套进度:")
    for i in trange(4, desc="外层", colour="magenta"):
        for j in trange(20, desc="  内层", leave=False, colour="cyan"):
            time.sleep(0.01)


def demo_custom():
    """自定义格式"""
    print("\n[10] 自定义格式:")
    fmt = "Sweeper: {n_fmt}/{total_fmt} [{bar:30}] {percentage:3.0f}%"
    for _ in tqdm(range(35), bar_format=fmt, colour="red"):
        time.sleep(0.03)
    fmt2 = "Launch: [{bar:20}] {n_fmt}s / {total_fmt}s"
    for _ in tqdm(range(10, 0, -1), bar_format=fmt2, colour="green", total=10, initial=0):
        time.sleep(0.2)


def demo_concurrent():
    """并发处理"""
    print("\n[11] 并发处理:")
    def work(x):
        time.sleep(random.uniform(0.02, 0.06))
        return x * x
    results = thread_map(work, range(1, 41), max_workers=8,
                         desc="多线程计算", colour="cyan")
    print(f"  结果: {results[:5]} ...")


def demo_training():
    """ML训练模拟"""
    print("\n[12] ML训练模拟:")
    for epoch in trange(1, 6, desc="Epochs", colour="magenta"):
        with tqdm(total=25, desc=f"  Train", colour="blue", leave=False) as bar:
            for _ in range(25):
                time.sleep(random.uniform(0.01, 0.03))
                bar.set_postfix(loss=f"{random.uniform(0.1, 1.0):.4f}")
                bar.update(1)
        tqdm.write(f"  [OK] Epoch {epoch} 完成")


DEMOS = {
    "basic": demo_basic,
    "colors": demo_colors,
    "download": demo_download,
    "nested": demo_nested,
    "custom": demo_custom,
    "concurrent": demo_concurrent,
    "training": demo_training,
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in DEMOS:
        print("用法: python run.py <demo_name>")
        print(f"可用: {', '.join(DEMOS.keys())}")
        sys.exit(1)
    DEMOS[sys.argv[1]]()
