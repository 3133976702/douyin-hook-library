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
    "避坑警告": [
        "做{topic}之前先看这条，这{number}个坑我全踩过",
        "{audience}最容易在{topic}上翻车，别急着动手",
        "先别开始{topic}，这个{tool}用错了只会更糟",
        "我花了{number}天才弄明白，{topic}一直错在这一步",
        "要不是有人提醒我，{topic}大概还要白做{number}遍",
    ],
    "挑战打卡": [
        "挑战{topic}第{number}天，今天终于{result}",
        "每天抽一点时间做{topic}，坚持{number}天后看能不能{result}",
        "我给自己定了个规矩，{audience}也可以一起打卡{topic}",
        "从今天起连续{number}天做{topic}，断一天就重来",
        "打卡第{number}天，{topic}已经能{result}了",
    ],
    "身份代入": [
        "作为{audience}，我早该懂{topic}这件事",
        "如果你也是{audience}，{topic}这条弯路你肯定走过",
        "别人眼里{topic}很简单，只有{audience}知道有多难",
        "{audience}的日常：白天做{topic}，晚上还在想{topic}",
        "当{audience}第{number}年，我才敢说{topic}靠的是{result}",
    ],
}

# 分类标签体系：每个类型打 1-2 个标签（涨粉/转化/共鸣/干货/娱乐）
CATEGORY_TAGS = {
    "筛选式": ["涨粉"],
    "悬念反转": ["涨粉", "娱乐"],
    "求工具式": ["转化", "干货"],
    "数字清单": ["干货"],
    "对比冲突": ["转化", "共鸣"],
    "情感共鸣": ["共鸣"],
    "教程实操": ["干货"],
    "避坑警告": ["干货", "转化"],
    "挑战打卡": ["涨粉", "共鸣"],
    "身份代入": ["共鸣", "涨粉"],
}

DEFAULTS = {"topic": "这件事", "audience": "认真做事的人",
            "result": "越做越顺", "tool": "小工具", "number": "3"}


def categories():
    return list(HOOKS)


def tags():
    """全部标签，按首次出现顺序返回。"""
    seen = []
    for ts in CATEGORY_TAGS.values():
        for t in ts:
            if t not in seen:
                seen.append(t)
    return seen


def by_tag(tag):
    """返回带该标签的钩子类型列表；未知标签抛 ValueError。"""
    if tag not in tags():
        raise ValueError(f"未知标签：{tag}，可选 {tags()}")
    return [c for c, ts in CATEGORY_TAGS.items() if tag in ts]


def generate(category=None, count=5, seed=None, tag=None, **slots):
    """按类型或标签生成钩子标题。

    category 与 tag 互斥：都为 None 时从全部类型里抽，只传其一则限定池子。
    """
    rng = random.Random(seed)
    if category is not None and tag is not None:
        raise ValueError("category 与 tag 只能选一个")
    if category is not None and category not in HOOKS:
        raise ValueError(f"未知类型：{category}，可选 {categories()}")
    allowed = HOOKS if tag is None else {c: HOOKS[c] for c in by_tag(tag)}
    pool = [(c, t) for c, ts in allowed.items()
            if category in (None, c) for t in ts]
    rng.shuffle(pool)
    values = {**DEFAULTS, **{k: str(v) for k, v in slots.items() if v}}
    return [{"category": c, "title": t.format(**values)} for c, t in pool[:count]]
