# 生成語音並寫入檔案
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import soundfile as sf

from cli_anything.luxtts.core import session
from cli_anything.luxtts.utils.luxtts_backend import generate_speech, load_model


def _ensure_model():
    model = session.get_model()
    if model is None:
        s = session.get_session()
        model = load_model(device=s.get("device", "cuda"), threads=4)
        session.set_model(model)
    return model


def do_generate(
    text: str,
    output_path: str,
    prompt_audio_path: Optional[str] = None,
    num_steps: int = 4,
    t_shift: float = 0.9,
    speed: float = 1.0,
    return_smooth: bool = False,
    duration: float = 5.0,
    rms: float = 0.01,
    json_output: bool = False,
) -> str:
    from cli_anything.luxtts.utils.luxtts_backend import encode_prompt

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    try:
        model = _ensure_model()
        encoded = session.get_encoded_prompt()

        if prompt_audio_path:
            path = Path(prompt_audio_path)
            if not path.exists():
                err = f"Prompt audio not found: {prompt_audio_path}"
                if json_output:
                    return json.dumps({"ok": False, "error": err})
                return err
            encoded = encode_prompt(model, str(path.resolve()), duration=duration, rms=rms)
            session.set_encoded_prompt(encoded)

        if encoded is None:
            err = "No encoded prompt. Use 'encode prompt AUDIO' or pass --prompt AUDIO."
            if json_output:
                return json.dumps({"ok": False, "error": err})
            return err

        wav = generate_speech(
            model, text, encoded,
            num_steps=num_steps, t_shift=t_shift, speed=speed, return_smooth=return_smooth,
        )
        arr = wav.numpy().squeeze()
        sf.write(str(out.resolve()), arr, 48000)
        msg = f"Saved: {out.resolve()}"
        if json_output:
            return json.dumps({"ok": True, "message": msg, "path": str(out.resolve())})
        return msg
    except Exception as e:
        err = str(e)
        if json_output:
            return json.dumps({"ok": False, "error": err})
        return f"Error: {err}"
