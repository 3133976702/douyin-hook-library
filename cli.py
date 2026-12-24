#!/usr/bin/env python3
"""命令行用法：python3 cli.py --category 筛选式 --topic 剪辑 --count 3

也可以按标签出稿：python3 cli.py --tag 共鸣 --topic 剪辑；
用 --list 查看全部类型及其标签。
"""
import argparse
import sys
from hooks import CATEGORY_TAGS, categories, generate, tags


def main():
    p = argparse.ArgumentParser(description="抖音钩子标题生成器")
    p.add_argument("--category", choices=categories(), help="钩子类型，不填则随机混合")
    p.add_argument("--tag", choices=tags(), help="按标签选类型，与 --category 互斥")
    p.add_argument("--list", action="store_true", help="列出全部类型及其标签后退出")
    p.add_argument("--topic", default=""); p.add_argument("--audience", default="")
    p.add_argument("--result", default=""); p.add_argument("--tool", default="")
    p.add_argument("--number", default=""); p.add_argument("--count", type=int, default=5)
    p.add_argument("--seed", type=int, default=None, help="固定随机种子可复现")
    a = p.parse_args()

    if a.list:
        for c in categories():
            print(f"[{c}] {'、'.join(CATEGORY_TAGS[c])}")
        return

    if a.category and a.tag:
        p.error("--category 与 --tag 只能选一个，不能同时使用")

    out = generate(a.category, a.count, a.seed, tag=a.tag, topic=a.topic,
                   audience=a.audience, result=a.result, tool=a.tool, number=a.number)
    for item in out:
        print(f"[{item['category']}] {item['title']}")
    if len(out) < a.count:
        print(f"提示：该筛选下只有 {len(out)} 条模板，已全部给出", file=sys.stderr)


if __name__ == "__main__":
    main()
