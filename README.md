# cli-anything-luxtts

以指令列操作 [LuxTTS](https://github.com/ysharma3501/LuxTTS) 的 **CLI harness**：載入模型、編碼參考音檔、生成語音克隆 TTS。適合人類操作與 agent 自動化（支援 `--json` 輸出）。

## 需求

- Python **3.10+**
- 實際推論需安裝 LuxTTS / ZipVoice 後端（見下方「安裝」）

## 安裝

### 從 GitHub 安裝（含 LuxTTS 後端）

無需先 clone，可直接用 pip 從遠端安裝（含 `[backend]` extra）：

```bash
pip install "cli-anything-luxtts[backend] @ git+https://github.com/mz038197/luxtts_cli.git"
```

若只要 harness、後端自行另行安裝，可省略 `[backend]`：

```bash
pip install "cli-anything-luxtts @ git+https://github.com/mz038197/luxtts_cli.git"
```

### 本機開發（可編輯安裝）

在專案根目錄（本 repo）以可編輯模式安裝：

```bash
pip install -e .
```

一併安裝 Git 上的 LuxTTS 依賴（extras `backend`）：

```bash
pip install -e ".[backend]"
```

若已自行 clone [LuxTTS](https://github.com/ysharma3501/LuxTTS)，也可在該目錄執行 `pip install -r requirements.txt`，或將該目錄加入 `PYTHONPATH`。

## 指令名稱

安裝後 console script 為：

```bash
cli-anything-luxtts --help
```

若找不到指令，可用模組方式執行：

```bash
python -m cli_anything.luxtts
```

（Windows 上亦可嘗試 `py -m cli_anything.luxtts`。）

## 使用方式

### REPL

不帶子指令時進入互動式 REPL：

```bash
cli-anything-luxtts
```

於提示字元 `luxtts>` 輸入 `help` / `exit`。

### 單次指令

```bash
cli-anything-luxtts model load --device cuda
cli-anything-luxtts model info
cli-anything-luxtts encode prompt ref.wav --duration 5
cli-anything-luxtts generate speech "Hello world" -o out.wav
```

### 一鍵流程

載入模型 → 編碼參考音 → 生成並寫入檔案：

```bash
cli-anything-luxtts run "要說的文字" ref.wav output.wav --device cuda
```

### 機器可讀輸出

於群組或子指令加上 `--json`，可取得單行 JSON，方便腳本或 agent 解析。

## 指令摘要

| 指令 | 說明 |
|------|------|
| `model load` | 載入模型（`--device`、`--threads`、`--model-path`） |
| `model info` | 顯示目前模型資訊 |
| `encode prompt AUDIO` | 從音檔編碼 prompt（`--duration`、`--rms`） |
| `generate speech TEXT -o OUT` | 依文字與 session 或 `--prompt` 生成語音 |
| `run TEXT REF_AUDIO OUTPUT` | 一鍵：載入 → encode → generate → 寫入 |

## 專案結構

| 路徑 | 說明 |
|------|------|
| `setup.py` | 套件名稱 `cli-anything-luxtts`、entry point、依賴 |
| `cli_anything/luxtts/luxtts_cli.py` | Click CLI 與 REPL |
| `cli_anything/luxtts/core/` | session、model、encode、generate |
| `cli_anything/luxtts/utils/` | 後端封裝 |
| `LUXTTS.md` | 架構、狀態模型、SOP 與參數說明 |

更完整的流程與設計說明請見 **[LUXTTS.md](./LUXTTS.md)**。

## 測試

```bash
pip install pytest
pytest cli_anything/luxtts/tests/
```

（部分 e2e 測試可能需 GPU 與完整後端環境。）

## 授權與上游

- 本 harness 為 LuxTTS 的 CLI 包裝；模型與推論邏輯屬上游 [LuxTTS](https://github.com/ysharma3501/LuxTTS) 專案，請遵循其授權與引用方式。
