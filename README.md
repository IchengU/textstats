# textstats

[![CI](https://github.com/IchengU/textstats/actions/workflows/ci.yml/badge.svg)](https://github.com/IchengU/textstats/actions/workflows/ci.yml)

统计文本文件的小工具：非空白字符数、不同单词数、出现最多的 5 个词。

## 环境要求

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## 安装

```bash
git clone <仓库地址>
cd textstats
uv sync
```

## 使用

```bash
uv run python -m textstats.cli sample.txt
```

输出：

```text
15:02:39 INFO     textstats.cli - 文件: sample.txt
15:02:39 INFO     textstats.cli - 非空白字符: 89
15:02:39 INFO     textstats.cli - 不同单词: 15
```

加 `-v` 可以看 DEBUG 级别的细节：

```bash
uv run python -m textstats.cli -v sample.txt
```

## 示例

`examples/async_demo.py` 演示 asyncio 串行与并发的耗时差别：

```bash
uv run python examples/async_demo.py
```

## 测试

```bash
uv run pytest
```

## 代码检查

```bash
uv run ruff check .
uv run ruff format --check .
```

## 目录结构

```text
.
├── src/textstats/
│   ├── stats.py      # 核心逻辑：字数、词频
│   └── cli.py        # 命令行入口
├── tests/            # pytest 用例
├── examples/         # 示例脚本
└── sample.txt
```
