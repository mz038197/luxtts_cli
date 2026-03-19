# 編碼參考音檔為 prompt
from __future__ import annotations

import json
from pathlib import Path

from cli_anything.luxtts.core import session
from cli_anything.luxtts.utils.luxtts_backend import encode_prompt, load_model


def do_encode(
    audio_path: str,
    duration: float = 5.0,
    rms: float = 0.01,
    json_output: bool = False,
) -> str:
    path = Path(audio_path)
    if not path.exists():
        err = f"Audio file not found: {audio_path}"
        if json_output:
            return json.dumps({"ok": False, "error": err})
        return err
    model = session.get_model()
    if model is None:
        try:
            s = session.get_session()
            model = load_model(device=s.get("device", "cuda"), threads=4)
            session.set_model(model)
        except Exception as e:
            err = f"Model not loaded and auto-load failed: {e}"
            if json_output:
                return json.dumps({"ok": False, "error": err})
            return err
    try:
        encoded = encode_prompt(model, str(path.resolve()), duration=duration, rms=rms)
        session.set_encoded_prompt(encoded)
        msg = f"Encoded prompt from {audio_path} (duration={duration}s, rms={rms})."
        if json_output:
            return json.dumps({"ok": True, "message": msg, "audio_path": str(path)})
        return msg
    except Exception as e:
        err = str(e)
        if json_output:
            return json.dumps({"ok": False, "error": err})
        return f"Error: {err}"
