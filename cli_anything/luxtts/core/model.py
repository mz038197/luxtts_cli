# 模型載入與資訊
from __future__ import annotations

import json
from typing import Optional

from cli_anything.luxtts.core import session
from cli_anything.luxtts.utils.luxtts_backend import load_model


def do_load(
    device: str = "cuda",
    threads: int = 4,
    model_path: Optional[str] = None,
    json_output: bool = False,
) -> str:
    try:
        model = load_model(model_path=model_path, device=device, threads=threads)
        session.set_model(model)
        session.set_device(device)
        session.set_model_path(model_path)
        msg = f"Model loaded (device={device})."
        if json_output:
            return json.dumps({"ok": True, "message": msg, "device": device})
        return msg
    except Exception as e:
        err = str(e)
        if json_output:
            return json.dumps({"ok": False, "error": err})
        return f"Error: {err}"


def do_info(json_output: bool = False) -> str:
    model = session.get_model()
    if model is None:
        msg = "No model loaded. Use 'model load' first."
        if json_output:
            return json.dumps({"ok": False, "message": msg, "loaded": False})
        return msg
    s = session.get_session()
    device = s.get("device", "?")
    path = s.get("model_path") or "YatharthS/LuxTTS"
    msg = f"Device: {device}, model: {path}"
    if json_output:
        return json.dumps({"ok": True, "loaded": True, "device": device, "model_path": path})
    return msg
