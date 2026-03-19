# LuxTTS CLI 測試計畫與結果

## 測試計畫

### 單元測試 (test_core.py)

- **session**: get_session / set_model / get_model / set_encoded_prompt / get_encoded_prompt
- **model.do_load**: 在無後端時應回傳錯誤（或 skip）；有後端時可驗證 load 與 session 更新
- **model.do_info**: 無模型時回傳「No model loaded」；有模型時回傳 device/path（可 mock）
- **encode.do_encode**: 檔案不存在時錯誤；可 mock 後端與 model 驗證參數傳遞
- **generate.do_generate**: 無 encoded prompt 且無 --prompt 時錯誤；可 mock 驗證寫檔路徑與參數

### E2E / 整合 (test_full_e2e.py)

- 以 subprocess 呼叫已安裝的 `cli-anything-luxtts --help`、`model info`（不依賴真實模型）
- 若有 LuxTTS 後端與測試用音檔：執行 `run TEXT REF OUTPUT` 並檢查輸出檔存在與取樣率

### 驗證項目

- `--json` 輸出為合法 JSON 且含預期欄位（ok, message/error）
- REPL 可啟動並接受 help / exit
- 安裝後 `cli-anything-luxtts` 在 PATH 可用

## 測試結果

執行：`py -m pytest cli_anything/luxtts/tests/ -v --tb=no`（從 agent-harness 目錄）

```
============================= test session starts =============================
platform win32 -- Python 3.13.0, pytest-9.0.2
collected 12 items

test_core.py::test_session_get_set_model PASSED
test_core.py::test_session_encoded_prompt PASSED
test_core.py::test_session_device_and_path PASSED
test_core.py::test_do_info_no_model PASSED
test_core.py::test_do_load_fails_without_backend PASSED
test_core.py::test_do_encode_file_not_found PASSED
test_core.py::test_do_generate_no_prompt PASSED
test_core.py::test_info_json_structure_when_loaded PASSED
test_full_e2e.py::TestCLISubprocess::test_help PASSED
test_full_e2e.py::TestCLISubprocess::test_model_info_no_model PASSED
test_full_e2e.py::TestCLISubprocess::test_model_info_json PASSED
test_full_e2e.py::TestCLISubprocess::test_run_requires_args PASSED

============================== 12 passed in ~0.5s ==============================
```

- 單元測試：session、model、encode、generate（含無後端／無 prompt 錯誤路徑）皆通過。
- E2E：`--help`、`model info`、`model info --json`、`run` 缺參失敗均通過。
- 使用 `--json` 時請放在子指令前，例如：`cli-anything-luxtts --json model info`。
