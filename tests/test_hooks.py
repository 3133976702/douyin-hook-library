import unittest
from hooks import CATEGORY_TAGS, HOOKS, by_tag, categories, generate, tags

class TestHooks(unittest.TestCase):
    def test_categories(self):
        self.assertIn("筛选式", categories())
        self.assertTrue(all(len(v) >= 3 for v in HOOKS.values()))
    def test_generate_fills_slots(self):
        out = generate("筛选式", count=2, seed=1, topic="剪辑", audience="新手")
        self.assertEqual(len(out), 2)
        self.assertTrue(all("{" not in o["title"] for o in out))
        self.assertTrue(all(o["category"] == "筛选式" for o in out))
    def test_seed_reproducible(self):
        self.assertEqual(generate(count=3, seed=42), generate(count=3, seed=42))
    def test_bad_category(self):
        with self.assertRaises(ValueError):
            generate("不存在的类型")

    def test_new_categories(self):
        for name in ("避坑警告", "挑战打卡", "身份代入"):
            self.assertIn(name, categories())
            self.assertGreaterEqual(len(HOOKS[name]), 4)

    def test_every_category_has_tags(self):
        self.assertEqual(set(CATEGORY_TAGS), set(HOOKS))
        self.assertTrue(all(1 <= len(v) <= 2 for v in CATEGORY_TAGS.values()))
        self.assertTrue(all(t in ("涨粉", "转化", "共鸣", "干货", "娱乐")
                            for v in CATEGORY_TAGS.values() for t in v))

    def test_by_tag(self):
        self.assertEqual(len(set(by_tag("共鸣"))), len(by_tag("共鸣")))
        self.assertIn("情感共鸣", by_tag("共鸣"))
        self.assertIn("筛选式", by_tag("涨粉"))
        for t in tags():
            types = by_tag(t)
            self.assertTrue(types)
            self.assertTrue(all(t in CATEGORY_TAGS[c] for c in types))

    def test_generate_by_tag(self):
        out = generate(tag="共鸣", count=5, seed=2, topic="剪辑")
        self.assertEqual(len(out), 5)
        self.assertTrue(all(o["category"] in by_tag("共鸣") for o in out))
        self.assertTrue(all("{" not in o["title"] for o in out))

    def test_generate_new_categories_fill_slots(self):
        for name in ("避坑警告", "挑战打卡", "身份代入"):
            out = generate(name, count=4, seed=3, topic="剪辑", audience="新手")
            self.assertTrue(all(o["category"] == name for o in out))
            self.assertTrue(all("{" not in o["title"] for o in out))

    def test_category_and_tag_exclusive(self):
        with self.assertRaises(ValueError):
            generate("筛选式", tag="涨粉")

    def test_unknown_tag(self):
        with self.assertRaises(ValueError):
            by_tag("不存在的标签")
        with self.assertRaises(ValueError):
            generate(tag="不存在的标签")

if __name__ == "__main__":
    unittest.main()
