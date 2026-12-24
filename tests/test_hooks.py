import unittest
from hooks import HOOKS, categories, generate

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

if __name__ == "__main__":
    unittest.main()
