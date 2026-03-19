# LuxTTS CLI harness — 可安裝套件
from setuptools import setup, find_namespace_packages

setup(
    name="cli-anything-luxtts",
    version="0.1.0",
    description="CLI harness for LuxTTS (voice cloning TTS)",
    python_requires=">=3.10",
    packages=find_namespace_packages(include=["cli_anything.*"]),
    install_requires=[
        "click>=8.0",
        "soundfile>=0.12.0",
    ],
    extras_require={
        "backend": [
            "Zipvoice @ git+https://github.com/ysharma3501/LuxTTS.git",
        ],
    },
    entry_points={
        "console_scripts": [
            "cli-anything-luxtts=cli_anything.luxtts.luxtts_cli:main",
        ],
    },
)
