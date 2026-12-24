#!/usr/bin/env python3
"""命令行用法：python3 cli.py --category 筛选式 --topic 剪辑 --count 3"""
import argparse
from hooks import HOOKS, categories, generate

def main():
    p = argparse.ArgumentParser(description="抖音钩子标题生成器")
    p.add_argument("--category", choices=categories(), help="钩子类型，不填则随机混合")
    p.add_argument("--topic", default=""); p.add_argument("--audience", default="")
    p.add_argument("--result", default=""); p.add_argument("--tool", default="")
    p.add_argument("--number", default=""); p.add_argument("--count", type=int, default=5)
    p.add_argument("--seed", type=int, default=None, help="固定随机种子可复现")
    a = p.parse_args()
    for item in generate(a.category, a.count, a.seed, topic=a.topic,
                         audience=a.audience, result=a.result, tool=a.tool, number=a.number):
        print(f"[{item['category']}] {item['title']}")

if __name__ == "__main__":
    main()
