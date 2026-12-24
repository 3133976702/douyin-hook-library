"""抖音短视频钩子文案库 + 标题生成器。

钩子类型来自对公开短视频的实看归纳（筛选式、悬念反转、求工具式等），
模板文字均为原创填空句式，不抄录任何具体视频文案。
"""
import random

# 每条模板用 {topic} {audience} {result} {tool} {number} 占位
HOOKS = {
    "筛选式": [
        "这条只发给{audience}，其他人划走就行",
        "如果你是{audience}，这条{topic}建议看完",
        "不是{audience}别点开，点了也用不上",
    ],
    "悬念反转": [
        "我本来以为{topic}很简单，直到试了第一次",
        "为什么{topic}总是失败？原因和你想的正好相反",
        "坚持{topic}{number}天后，变化大到我自己都不信",
    ],
    "求工具式": [
        "谁做谁顺手，关键得用对这个{tool}",
        "把{topic}拆开讲清楚，工具还是免费的",
        "别再手动做{topic}了，这个{tool}一句话搞定",
    ],
    "数字清单": [
        "{topic}最容易踩的{number}个坑，第{number}个最常见",
        "做{topic}前先看这{number}条，能省一半时间",
        "{number}个{topic}小技巧，最后一个很少有人知道",
    ],
    "对比冲突": [
        "同样是{topic}，为什么别人{result}，你却原地踏步",
        "新手和老手做{topic}，差距就藏在这个细节里",
        "花钱的{topic}和免费的{topic}，实测差距居然这么大",
    ],
    "情感共鸣": [
        "长大后才懂，{topic}原来是这么回事",
        "有些{topic}，错过一次就再也回不去了",
        "如果你也经历过{topic}，这条你一定看得懂",
    ],
    "教程实操": [
        "{topic}全流程拆解，从想法到成品一步不落",
        "手把手教你{topic}，看完就能自己做",
        "我把{topic}的踩坑过程全记录下来了，照着避",
    ],
}

DEFAULTS = {"topic": "这件事", "audience": "认真做事的人",
            "result": "越做越顺", "tool": "小工具", "number": "3"}

def categories():
    return list(HOOKS)

def generate(category=None, count=5, seed=None, **slots):
    """按类型生成钩子标题；category 为 None 时从全部类型里抽。"""
    rng = random.Random(seed)
    if category is not None and category not in HOOKS:
        raise ValueError(f"未知类型：{category}，可选 {categories()}")
    pool = [(c, t) for c, ts in HOOKS.items() if category in (None, c) for t in ts]
    rng.shuffle(pool)
    values = {**DEFAULTS, **{k: str(v) for k, v in slots.items() if v}}
    return [{"category": c, "title": t.format(**values)} for c, t in pool[:count]]
