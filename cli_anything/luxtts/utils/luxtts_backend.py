# 封裝 zipvoice.luxvoice.LuxTTS，供 CLI 呼叫
from __future__ import annotations

from typing import Any, Optional

_import_error: Optional[Exception] = None
try:
    from zipvoice.luxvoice import LuxTTS as _LuxTTS
except ImportError as e:
    _LuxTTS = None
    _import_error = e


def get_lux_tts_class():
    if _LuxTTS is None:
        raise RuntimeError(
            "LuxTTS 後端未安裝。請先安裝 LuxTTS："
            " pip install -r requirements.txt（在 LuxTTS 專案目錄），"
            " 或 pip install git+https://github.com/ysharma3501/LuxTTS.git"
        ) from (_import_error if _import_error is not None else None)
    return _LuxTTS


def load_model(
    model_path: Optional[str] = None,
    device: str = "cuda",
    threads: int = 4,
) -> Any:
    cls = get_lux_tts_class()
    path = model_path or "YatharthS/LuxTTS"
    return cls(path, device=device, threads=threads)


def encode_prompt(
    model: Any,
    prompt_audio: str,
    duration: float = 5.0,
    rms: float = 0.01,
) -> dict:
    return model.encode_prompt(prompt_audio, duration=duration, rms=rms)


def generate_speech(
    model: Any,
    text: str,
    encoded_prompt: dict,
    num_steps: int = 4,
    t_shift: float = 0.9,
    speed: float = 1.0,
    return_smooth: bool = False,
) -> Any:
    return model.generate_speech(
        text,
        encoded_prompt,
        num_steps=num_steps,
        t_shift=t_shift,
        speed=speed,
        return_smooth=return_smooth,
    )
