# 單例 session：目前模型與編碼後的 prompt
from typing import Any, Optional

_SESSION: dict[str, Any] = {
    "model": None,       # LuxTTS 實例
    "encoded_prompt": None,
    "device": "cuda",
    "model_path": None,
}


def get_session() -> dict:
    return _SESSION


def set_model(model: Any) -> None:
    _SESSION["model"] = model


def get_model() -> Optional[Any]:
    return _SESSION["model"]


def set_encoded_prompt(encoded: dict) -> None:
    _SESSION["encoded_prompt"] = encoded


def get_encoded_prompt() -> Optional[dict]:
    return _SESSION["encoded_prompt"]


def set_device(device: str) -> None:
    _SESSION["device"] = device


def set_model_path(path: Optional[str]) -> None:
    _SESSION["model_path"] = path
