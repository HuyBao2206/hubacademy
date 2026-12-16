import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Publishing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for folder in ("content", "site", "media"):
            shutil.copytree(folder, self.root/folder)
        self.script = Path("build.py").resolve()

    def build(self, success=True):
        result = subprocess.run([sys.executable, self.script], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stderr

    def test_discovery(self):
        # The fixture lives only in this test's working copy.
        extra = self.root/"content"/"extra"
        extra.mkdir()
        (extra/"demo.field.toml").write_text('title="Mới"\nsummary="Thử"')
        (extra/"demo-topic.topic.toml").write_text('title="Mục"\nfield="demo"\nsummary="Thử"')
        source = (self.root/"content"/"tuong-quan.md").read_text()
        article = source.replace('topic = "bang-chung"', 'topic = "demo-topic"').replace('featured = 1', '')
        (extra/"demo-first.md").write_text(article + """
## Kiểm tra thành phần

```hub
type = "line"
title = "Đường"
labels = ["A", "B"]
values = [-1, 2]
```

```hub
type = "timeline"
title = "Mốc"
items = ["A", "B"]
```

```hub
type = "relation"
title = "Liên hệ"
items = ["A", "B"]
```

![Minh họa](media/balance.svg)
""")
        (extra/"demo-second.md").write_text(article)
        self.build()
        dist = self.root/"dist"
        self.assertIn('href="demo.html"', (dist/"thu-vien.html").read_text())
        self.assertIn('href="demo-topic.html"', (dist/"demo.html").read_text())
        self.assertIn('href="demo-first.html"', (dist/"demo-topic.html").read_text())
        html = (dist/"demo-first.html").read_text()
        for part in ('href="demo-second.html"', '<polyline', 'widget timeline', 'widget relation',
                     'src="media/balance.svg"', 'class="toc"', 'class="quiz"', '<table'):
            self.assertIn(part, html)
        idx = json.loads((dist/"index.json").read_text())
        self.assertTrue(any(x["url"]=="demo-first.html#term-1" for x in idx))
        self.assertIn('<math display="block"', (dist/"chi-phi-co-hoi.html").read_text())

    def test_broken_reference(self):
        with (self.root/"content"/"tuong-quan.md").open("a") as f:
            f.write("\n\n[Hỏng](chi-phi-co-hoi.html#missing)\n")
        self.assertIn('chi-phi-co-hoi.html#missing', self.build(False))

    def test_duplicate_slug(self):
        (self.root/"content"/"tu-duy.topic.toml").write_text('')
        self.assertIn('Slug', self.build(False))
