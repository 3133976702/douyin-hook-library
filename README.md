# douyin-hook-library

抖音短视频钩子文案库 + 标题生成器：按类型筛选原创填空模板，一键生成可改的标题草稿。

## 功能

- 7 类钩子：筛选式、悬念反转、求工具式、数字清单、对比冲突、情感共鸣、教程实操
- 类型归纳自实看短视频的传播规律；模板文字为原创句式，不抄录具体视频文案
- 填空槽位：`topic / audience / result / tool / number`，不填用默认值
- 支持固定随机种子，结果可复现；零依赖，Python 3.8+

## 安装

```bash
git clone <仓库地址>
cd douyin-hook-library
```

无需安装第三方包。

## 用法

命令行：

```bash
python3 cli.py --category 筛选式 --topic 剪辑 --audience 新手 --count 3
python3 cli.py --topic 代码做视频 --tool Remotion --seed 7
```

代码调用：

```python
from hooks import generate
for item in generate(topic="代码做视频", tool="Remotion", count=5, seed=7):
    print(item["category"], item["title"])
```

## 示例输出

```
[求工具式] 把代码做视频拆开讲清楚，工具还是免费的
[教程实操] 代码做视频全流程拆解，从想法到成品一步不落
```

生成的标题是草稿，请结合你的真实内容改写，不要夸大承诺。

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## 许可

MIT

## 新增类型与标签筛选

钩子类型扩到 10 类，新增「避坑警告」「挑战打卡」「身份代入」。每类带标签（涨粉/转化/共鸣/干货/娱乐），可按标签筛选：

```bash
python3 cli.py --list              # 列出全部类型及标签
python3 cli.py --tag 干货 --topic 剪辑 --count 3
```

代码里：`generate(tag="干货", topic="剪辑")`；`by_tag("干货")` 返回该标签下的类型。`category` 与 `tag` 不能同时传。
