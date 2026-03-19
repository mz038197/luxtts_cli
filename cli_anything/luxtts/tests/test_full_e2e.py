# E2E / 子流程測試：呼叫已安裝的 CLI
from __future__ import annotations

import json
import os
import subprocess
import sys


def _resolve_cli():
    """解析要執行的 CLI 指令名稱；支援 CLИ_ANYTHING_FORCE_INSTALLED 強制用已安裝。"""
    if os.environ.get("CLI_ANYTHING_FORCE_INSTALLED"):
        return "cli-anything-luxtts"
    # 開發時可用 python -m
    return [sys.executable, "-m", "cli_anything.luxtts"]


def _run_cli(args: list, env=None):
    cmd = _resolve_cli()
    if isinstance(cmd, str):
        cmd = [cmd] + args
    else:
        cmd = cmd + args
    env = env or os.environ.copy()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=30, env=env, cwd=os.getcwd())
    return r.returncode, r.stdout, r.stderr


class TestCLISubprocess:
    """透過 subprocess 測試已安裝的 cli-anything-luxtts 或 python -m。"""

    def test_help(self):
        code, out, err = _run_cli(["--help"])
        assert code == 0
        assert "LuxTTS" in out or "luxtts" in out.lower()
        assert "model" in out and "encode" in out and "generate" in out and "run" in out

    def test_model_info_no_model(self):
        code, out, err = _run_cli(["model", "info"])
        assert code == 0
        assert "No model loaded" in out or "loaded" in out

    def test_model_info_json(self):
        # --json 須在子指令前傳給根 group
        code, out, err = _run_cli(["--json", "model", "info"])
        assert code == 0, f"stdout={out!r} stderr={err!r}"
        data = json.loads((out or err).strip())
        assert "loaded" in data

    def test_run_requires_args(self):
        code, out, err = _run_cli(["run"])
        assert code != 0
