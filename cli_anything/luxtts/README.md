# LuxTTS CLI Harness

以指令列操作 [LuxTTS](https://github.com/ysharma3501/LuxTTS) 語音克隆 TTS：載入模型、編碼參考音、生成語音。

## 安裝

1. 安裝本 harness（可編輯安裝以便開發）：
   ```bash
   cd agent-harness
   pip install -e .
   ```
2. 安裝 LuxTTS 後端（若尚未安裝）：
   ```bash
   # 在 LuxTTS 專案目錄
   pip install -r requirements.txt
   ```
   或將 LuxTTS 專案目錄加入 `PYTHONPATH`，或安裝：
   ```bash
   pip install git+https://github.com/ysharma3501/LuxTTS.git
   ```
   若使用 `pip install -e ".[backend]"` 會一併安裝依賴的 LuxTTS。

## 使用方式

- 若安裝後指令找不到，可用：`py -m cli_anything.luxtts`（Windows）或 `python -m cli_anything.luxtts`。

- **REPL**（預設）：不帶子指令時進入互動式 REPL。
  ```bash
  cli-anything-luxtts
  ```
- **單次指令**：
  ```bash
  cli-anything-luxtts model load --device cuda
  cli-anything-luxtts model info
  cli-anything-luxtts encode prompt ref.wav --duration 5
  cli-anything-luxtts generate speech "Hello world" -o out.wav
  ```
- **一鍵生成**：
  ```bash
  cli-anything-luxtts run "要說的文字" ref.wav output.wav --device cuda
  ```
- **機器可讀輸出**：加上 `--json` 可得到 JSON 結果，方便 agent 解析。

## 指令摘要

| 指令 | 說明 |
|------|------|
| `model load` | 載入模型（可選 `--device`、`--threads`、`--model-path`） |
| `model info` | 顯示目前模型資訊 |
| `encode prompt AUDIO` | 從音檔編碼 prompt（可選 `--duration`、`--rms`） |
| `generate speech TEXT -o OUT` | 依文字與 session 或 `--prompt` 生成語音 |
| `run TEXT REF_AUDIO OUTPUT` | 一鍵：載入 → encode → generate → 寫入 |

詳細流程與參數見 `LUXTTS.md`。
