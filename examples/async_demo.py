"""演示串行与并发的耗时差别。"""

import asyncio
import time


async def fetch(name: str, delay: float) -> str: #模拟任务
    """模拟一次网络请求：等 delay 秒后返回。"""
    print(f"{name} 开始")
    await asyncio.sleep(delay)        # ← 关键：异步等待
    print(f"{name} 结束")
    return f"{name} 完成"


async def run_serial() -> None:
    """一个等完再等下一个。"""
    started = time.perf_counter()
    for name in ("A", "B", "C"):
        await fetch(name, 1.0)
    print(f"串行耗时: {time.perf_counter() - started:.2f}s")


async def run_concurrent() -> None:
    """三个同时开始。"""
    started = time.perf_counter()
    await asyncio.gather(
        fetch("A", 1.0),
        fetch("B", 1.0),
        fetch("C", 1.0),
    )
    print(f"并发耗时: {time.perf_counter() - started:.2f}s")


async def main() -> None:
    print("=== 串行 ===")
    await run_serial()
    print("=== 并发 ===")
    await run_concurrent()


if __name__ == "__main__":
    asyncio.run(main())