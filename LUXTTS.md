# LuxTTS CLI Harness — 標準作業程序 (SOP)

## 目標軟體

- **名稱**: LuxTTS
- **來源**: https://github.com/ysharma3501/LuxTTS
- **性質**: 輕量級 TTS 語音克隆模型（基於 ZipVoice），48kHz、約 150x 即時速度

## 架構摘要

- **後端**: 使用專案內 `zipvoice.luxvoice.LuxTTS`，不重新實作推論。
- **狀態**: Session 內維護「目前模型」與「目前編碼後的 prompt」（可選），供 REPL 連續生成。
- **輸出**: 支援 `--json` 機器可讀輸出，供 agent 解析。

## 指令群組

### 1. `model`

| 指令 | 說明 |
|------|------|
| `model load [--device cuda\|cpu\|mps] [--threads N] [--model-path PATH]` | 載入 LuxTTS 模型，可選裝置與 HuggingFace 路徑 |
| `model info` | 輸出目前載入的裝置、模型路徑等（--json 時為結構化） |

### 2. `encode`

| 指令 | 說明 |
|------|------|
| `encode prompt AUDIO_PATH [--duration SEC] [--rms VAL]` | 從參考音檔編碼 prompt，存於 session；可選 duration（秒）、rms |

### 3. `generate`

| 指令 | 說明 |
|------|------|
| `generate speech TEXT -o OUTPUT_PATH [--prompt PATH] [--num-steps N] [--t-shift VAL] [--speed VAL] [--smooth]` | 依文字與（檔案或 session）prompt 生成語音並寫入 OUTPUT_PATH；可選取樣參數 |

### 4. `run`（一鍵流程）

| 指令 | 說明 |
|------|------|
| `run TEXT REF_AUDIO OUTPUT_PATH [--device DEV] [--num-steps N] [--rms VAL] ...` | 不進入 REPL：載入模型 → encode REF_AUDIO → generate → 寫入 OUTPUT_PATH，支援與 encode/generate 相容的選項 |

## 狀態模型

- **model**: 當前已載入的 `LuxTTS` 實例（可 lazy load，即第一次需要時再 load）。
- **encoded_prompt**: 最近一次 `encode prompt` 的結果（dict），供後續 `generate speech` 不帶 `--prompt` 時使用。

## 輸出格式

- 預設：人類可讀訊息（例如 "Model loaded (cuda)."、"Saved: out.wav"）。
- `--json`：單行 JSON，例如 `{"ok": true, "message": "...", "path": "..."}` 或 `{"ok": false, "error": "..."}`。

## 依賴與環境

- 需先安裝 LuxTTS 專案依賴：`pip install -r requirements.txt`（在 LuxTTS 目錄）或透過 harness 的 `setup.py` 依賴安裝。
- 首次 `encode` 可能較慢（librosa 等初始化）。

## 檔案配置

- `core/session.py`: 存放 model、encoded_prompt 的 session 狀態。
- `core/model.py`: 封裝 load / info。
- `core/encode.py`: 封裝 encode_prompt。
- `core/generate.py`: 封裝 generate_speech 與寫檔。
- `utils/luxtts_backend.py`: 封裝對 `zipvoice.luxvoice.LuxTTS` 的呼叫（可選，或直接在 core 內 import）。
- `luxtts_cli.py`: Click 群組與 REPL 預設。
