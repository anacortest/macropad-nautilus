"""Verify approval, matching, toolbar shortcuts, submenus and persistence."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from build import build

bundle = build()
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, HOME=tmp, XDG_RUNTIME_DIR=tmp, XDG_DATA_HOME=tmp, XDG_STATE_HOME=tmp)
    config = Path(tmp) / "config.json"
    base = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else dict(
        version=1, instances=[dict(id="rail")], panels=dict(default_root=dict(title="Desktop", buttons=[])))
    rail = base["instances"][0]["id"]
    config.write_text(json.dumps(base))
    daemon = subprocess.Popen(["macro-deckd", "--mock", "--headless", "--config", config], env=env)

    def ctl(*args, fail=False):
        result = subprocess.run(["macro-deckctl", *args], env=env, text=True, capture_output=True, timeout=5)
        assert (result.returncode != 0) == fail, (args, result.stderr)
        return result.stdout

    try:
        for _ in range(100):
            if (Path(tmp) / "macro-deck.sock").exists():
                break
            time.sleep(.02)
        before = config.read_bytes()
        assert "Ctrl+W" in ctl("import-profile", bundle, fail=True)
        assert config.read_bytes() == before
        ctl("import-profile", bundle, "--approve")
        ctl("import-profile", bundle, "--approve", fail=True)
        for app in ("nautilus", "Nautilus", "org.gnome.Nautilus"):
            ctl("mock-focus", app)
            assert json.loads(ctl("state", rail))["stack"] == ["nautilus_root"]
        for key, codes in [("files_up", [56, 103]), ("files_folder", [29, 42, 49]),
                           ("files_hidden", [29, 35]), ("files_rename", [60])]:
            assert json.loads(ctl("trigger-button", rail, key))["codes"] == codes
        for panel, key, codes in [("tabs", "open", [29, 28]), ("view", "list", [29, 2])]:
            ctl("trigger-button", rail, "files_" + panel)
            assert json.loads(ctl("trigger-button", rail, "files_" + key))["codes"] == codes
            ctl("stack-op", rail, "home")
        ctl("mock-focus", "org.gnome.NautilusPreviewer")
        assert "nautilus_root" not in json.loads(ctl("state", rail))["stack"]
        ctl("mock-focus", "org.gnome.Nautilus")
        if len(sys.argv)>1:
            ctl("restore-profile", "@all", "--approve")
            assert json.loads(ctl("state", rail))["stack"][0] == "nautilus_root"
        ctl("reload-config")
        assert "nautilus_root" in json.loads(config.read_text())["profiles"]
        print("Nautilus installation and shortcuts passed")
    finally:
        daemon.terminate()
        daemon.wait(timeout=3)
