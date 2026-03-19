# 單元測試：session、model、encode、generate（mock 後端）
from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock

import pytest

from cli_anything.luxtts.core import session
from cli_anything.luxtts.core.session import (
    get_session,
    get_model,
    set_model,
    set_encoded_prompt,
    get_encoded_prompt,
    set_device,
    set_model_path,
)
from cli_anything.luxtts.core.model import do_info, do_load
from cli_anything.luxtts.core.encode import do_encode
from cli_anything.luxtts.core.generate import do_generate


# ---- session ----
def test_session_get_set_model():
    get_session()["model"] = None
    assert get_model() is None
    obj = MagicMock()
    set_model(obj)
    assert get_model() is obj


def test_session_encoded_prompt():
    set_encoded_prompt(None)
    assert get_encoded_prompt() is None
    enc = {"prompt_tokens": 1}
    set_encoded_prompt(enc)
    assert get_encoded_prompt() is enc


def test_session_device_and_path():
    set_device("cpu")
    assert get_session()["device"] == "cpu"
    set_model_path("/foo/bar")
    assert get_session()["model_path"] == "/foo/bar"


# ---- model do_info (無模型) ----
def test_do_info_no_model():
    # 確保無模型狀態，避免受其他測試影響
    session.get_session()["model"] = None
    set_model(None)
    out = do_info(json_output=False)
    assert "No model loaded" in out
    j = do_info(json_output=True)
    data = json.loads(j)
    assert data.get("loaded") is False


# ---- model do_load 失敗（無後端）時回傳錯誤 ----
def test_do_load_fails_without_backend():
    set_model(None)
    out = do_load(device="cpu", json_output=False)
    assert "Error" in out or "LuxTTS" in out or "zipvoice" in out or "未安裝" in out or "安裝" in out
    j = do_load(device="cpu", json_output=True)
    data = json.loads(j)
    assert data.get("ok") is False
    assert "error" in data


# ---- encode 檔案不存在 ----
def test_do_encode_file_not_found():
    set_model(MagicMock())
    out = do_encode("/nonexistent.wav", json_output=False)
    assert "not found" in out.lower() or "Error" in out
    j = do_encode("/nonexistent.wav", json_output=True)
    data = json.loads(j)
    assert data.get("ok") is False


# ---- generate 無 prompt ----
def test_do_generate_no_prompt():
    set_model(MagicMock())
    set_encoded_prompt(None)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        out_path = f.name
    try:
        out = do_generate("hello", out_path, prompt_audio_path=None, json_output=False)
        assert "No encoded prompt" in out or "error" in out.lower()
        j = do_generate("hello", out_path, prompt_audio_path=None, json_output=True)
        data = json.loads(j)
        assert data.get("ok") is False
    finally:
        Path(out_path).unlink(missing_ok=True)


# ---- JSON 結構 ----
def test_info_json_structure_when_loaded():
    set_model(MagicMock())
    set_device("cuda")
    set_model_path(None)
    j = do_info(json_output=True)
    data = json.loads(j)
    assert "loaded" in data
    assert "device" in data or "message" in data
