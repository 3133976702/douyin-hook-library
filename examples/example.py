from hooks import generate
for item in generate(topic="代码做视频", tool="Remotion", count=5, seed=7):
    print(f"[{item['category']}] {item['title']}")
