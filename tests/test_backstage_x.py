import os, tempfile
from backstage_x import core

def test_scaffold():
    d = tempfile.mkdtemp()
    dest, files = core.scaffold("demo", d)
    assert os.path.exists(os.path.join(dest, "package.json"))
    assert os.path.exists(os.path.join(dest, "src", "index.ts"))
