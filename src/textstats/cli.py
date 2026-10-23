"""命令行入口：统计一个文本文件的词频。"""

import argparse
import logging
import time
from pathlib import Path

from textstats.stats import count_chars, word_frequencies

# ① 模块级创建 logger，名字写死，不用 __name__
logger = logging.getLogger("textstats.cli")


def main() -> None:
    parser = argparse.ArgumentParser(description="统计一个文本文件")
    parser.add_argument("path", type=Path, help="要统计的文件")
    parser.add_argument("-v", "--verbose", action="store_true", help="输出调试日志")
    args = parser.parse_args()

    # ② 只在入口配置一次格式和门槛
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)-8s %(name)s - %(message)s",
        datefmt="%H:%M:%S",
    )

    started = time.perf_counter()  # ③ 计时起点

    logger.debug("开始处理 %s", args.path)
    text = args.path.read_text(encoding="utf-8")
    logger.debug("读取到 %d 个字符", len(text))
    readtime = (time.perf_counter() - started) * 1000
    freqs = word_frequencies(text)
    top = sorted(freqs.items(), key=lambda item: item[1], reverse=True)[:5]

    # ④ 结果用 INFO，细节用 DEBUG
    logger.info("文件: %s", args.path)
    logger.info("非空白字符: %d", count_chars(text))
    logger.info("不同单词: %d", len(freqs))

    for word, count in top:
        logger.info("  %-12s %d", word, count)

    elapsed_ms = (time.perf_counter() - started) * 1000  # ⑤ 算出耗时
    logger.info("读取时间: %.1f ms", readtime)
    logger.info("统计耗时: %.1f ms", elapsed_ms - readtime)


if __name__ == "__main__":
    main()
