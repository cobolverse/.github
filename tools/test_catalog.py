import unittest
from catalog import render


class Catalog(unittest.TestCase):
    def test_projection(self):
        source = "Header\n## The catalog\nold\n## How it fits together\nFooter"
        p = {
            "owner": "cobolverse",
            "repo": "demo",
            "description": "A | B",
            "site": "yes",
        }
        result = render(source, [p])
        self.assertTrue(result.startswith("Header"))
        self.assertTrue(result.endswith("Footer"))
        self.assertIn("A &#124; B", result)
        self.assertIn("https://cobolverse.github.io/demo/", result)
        self.assertEqual(result, render(result, [p]))
        self.assertNotIn("[Open]", render(source, [dict(p, site="")]))
        for invalid in [[], [p, p], [dict(p, repo="../bad")]]:
            with self.assertRaises(ValueError):
                render(source, invalid)


if __name__ == "__main__":
    unittest.main()
