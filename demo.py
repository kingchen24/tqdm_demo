#!/usr/bin/env python3
"""
tqdm 炫酷演示 - 基于 tqdm (29k+ stars) 的改造学习项目
展示进度条的多种趣味玩法：彩色进度条、嵌套进度、文件下载模拟、
批量处理、并发任务、自定义格式等
"""

import io
import time
import random
import os
import sys

# Windows 控制台 UTF-8 支持
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

from tqdm import tqdm, trange
from tqdm.contrib.concurrent import thread_map

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SEP = "-" * 60


def section(title: str):
    """打印分隔标题"""
    print(f"\n{SEP}")
    print(f"  {title}")
    print(f"{SEP}")


def demo_basic():
    """1. 基础进度条"""
    section("1. 基础进度条 - 循环中显示进度")
    for _ in tqdm(range(100), desc="基础循环", colour="green"):
        time.sleep(0.02)


def demo_trange():
    """2. trange 快捷方式"""
    section("2. trange - tqdm(range()) 的快捷方式")
    for _ in trange(50, desc="trange快捷", colour="blue"):
        time.sleep(0.03)


def demo_colors():
    """3. 彩色进度条"""
    section("3. 彩色进度条 - 支持多种颜色")
    colors = ["red", "green", "blue", "yellow", "magenta", "cyan", "white"]
    for color in colors:
        for _ in tqdm(range(30), desc=f"  {color:>8}", colour=color,
                       bar_format="{desc}: {percentage:3.0f}%|{bar}| {n_fmt}/{total_fmt}"):
            time.sleep(0.02)


def demo_bar_styles():
    """4. 不同进度条样式"""
    section("4. 进度条样式 - ASCII / Unicode方块")
    for name, ascii_mode in [("ASCII 样式", True), ("Unicode 方块", False)]:
        for _ in tqdm(range(30), desc=f"  {name}", ascii=ascii_mode,
                       colour="yellow"):
            time.sleep(0.02)


def demo_nested():
    """5. 嵌套进度条"""
    section("5. 嵌套进度条 - 内外层同时显示")
    for i in trange(5, desc="外层任务", colour="magenta"):
        for j in trange(20, desc="  内层子任务", leave=False, colour="cyan"):
            time.sleep(0.015)
            if j % 10 == 0:
                tqdm.write(f"  >>> 处理批次 {i+1}, 项目 {j+1}")


def demo_download():
    """6. 模拟文件下载"""
    section("6. 模拟文件下载 - 带速度/大小的进度")
    total_bytes = 50 * 1024 * 1024  # 50MB
    chunk_size = 1024 * 256
    with tqdm(total=total_bytes, unit="B", unit_scale=True,
              unit_divisor=1024, desc="下载 file.zip",
              colour="green", bar_format="{desc}: {percentage:3.0f}%|{bar}| "
              "{n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]") as pbar:
        downloaded = 0
        while downloaded < total_bytes:
            time.sleep(random.uniform(0.01, 0.05))
            dl = min(chunk_size, total_bytes - downloaded)
            pbar.update(dl)
            downloaded += dl


def demo_processing():
    """7. 模拟批量数据处理"""
    section("7. 批量处理 - 手动 update 控制进度")
    items = [f"data_{i}.csv" for i in range(1, 51)]
    with tqdm(total=len(items), desc="处理数据文件",
              colour="blue", unit="个") as pbar:
        for item in items:
            time.sleep(random.uniform(0.02, 0.1))
            pbar.set_postfix_str(f"当前: {item}", refresh=False)
            pbar.update(1)


def demo_description():
    """8. 动态描述更新"""
    section("8. 动态描述 - 实时更新任务名称")
    tasks = ["初始化...", "加载模型...", "读取配置...", "连接数据库...",
             "预处理数据...", "开始训练...", "保存结果...", "完成!"]
    with tqdm(total=len(tasks), colour="yellow", bar_format="{desc}") as pbar:
        for task in tasks:
            pbar.set_description(f"  {task}")
            pbar.update(1)
            time.sleep(0.4)


def demo_writing():
    """9. tqdm.write - 不打断进度条的日志"""
    section("9. tqdm.write - 进度条中插入日志")
    for i in trange(30, desc="任务进度", colour="magenta"):
        time.sleep(0.05)
        if i % 10 == 5:
            tqdm.write(f"  [LOG] 已完成 {i}/30 项")


def demo_custom_format():
    """10. 自定义格式 - 完全控制输出"""
    section("10. 自定义格式 - 创意进度条")
    bar_fmt = "Sweeper: {n_fmt}/{total_fmt} [{bar:40}] {percentage:3.0f}% | {elapsed}"
    for _ in tqdm(range(40), desc="", bar_format=bar_fmt, colour="red"):
        time.sleep(0.03)

    bar_fmt2 = "Launch: [{bar:30}] {n_fmt}s / {total_fmt}s"
    for _ in tqdm(range(10, 0, -1), desc="", bar_format=bar_fmt2, colour="green",
                   total=10, initial=0):
        time.sleep(0.3)


def demo_concurrent():
    """11. 并发处理演示"""
    section("11. 并发处理 - thread_map 多线程带进度")
    def slow_square(x):
        time.sleep(random.uniform(0.02, 0.08))
        return x * x

    results = thread_map(slow_square, range(1, 51),
                         max_workers=8, desc="多线程计算",
                         colour="cyan", unit="个")
    print(f"  结果示例: {results[:5]} ...")


def demo_combined():
    """12. 综合演示 - 模拟 ML 训练"""
    section("12. 综合演示 - 模拟机器学习训练过程")

    epochs = 10
    batches_per_epoch = 30

    print("  [Training] 开始训练神经网络...")
    for epoch in trange(1, epochs + 1, desc="Epochs", colour="magenta",
                         position=0):
        with tqdm(total=batches_per_epoch, desc=f"  Train E{epoch}",
                  bar_format="{desc}: {percentage:3.0f}%|{bar:25}| "
                  "{n_fmt}/{total_fmt} [{elapsed}<{remaining}]",
                  colour="blue", position=1, leave=False) as train_bar:
            for _ in range(batches_per_epoch):
                time.sleep(random.uniform(0.01, 0.03))
                loss = 2.0 * (1 - epoch / epochs) * random.uniform(0.5, 1.5)
                train_bar.set_postfix(loss=f"{loss:.4f}")
                train_bar.update(1)

        time.sleep(0.1)
        acc = 0.5 + 0.5 * (epoch / epochs)
        tqdm.write(f"  [OK] Epoch {epoch:2d} 完成 | "
                   f"train_loss={2.0*(1-epoch/epochs):.4f} | val_acc={acc:.2%}")


def main():
    """主函数 - 运行全部演示"""
    print("""
+==========================================================+
|        tqdm 炫酷演示 - Progress Bars Made Fun!          |
|         基于 tqdm (29,000+ GitHub Stars)                  |
+==========================================================+
""")

    demos = [
        ("基础进度条", demo_basic),
        ("trange 快捷方式", demo_trange),
        ("彩色进度条", demo_colors),
        ("进度条样式", demo_bar_styles),
        ("嵌套进度条", demo_nested),
        ("模拟文件下载", demo_download),
        ("批量数据处理", demo_processing),
        ("动态描述更新", demo_description),
        ("进度条中写日志", demo_writing),
        ("自定义格式", demo_custom_format),
        ("并发处理", demo_concurrent),
        ("综合训练模拟", demo_combined),
    ]

    for i, (name, func) in enumerate(demos):
        print(f"\n>>> [{i+1}/{len(demos)}] 运行: {name}")
        func()
        time.sleep(0.3)

    print(f"""
{SEP}
  [DONE] 全部演示完成! 共 {len(demos)} 个示例展示了 tqdm 的强大功能:
  - 基础循环进度  - 彩色/ASCII样式  - 嵌套进度
  - 下载/处理模拟  - 动态描述更新    - tqdm.write日志
  - 并发进度条     - 自定义格式      - ML训练模拟
{SEP}
""")


if __name__ == "__main__":
    main()
