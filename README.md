# FastAPI Hello API

一個可部署至 Render 的簡單 FastAPI API。

## API

```http
GET /
```

回應：

```json
{"message":"Hello"}
```

FastAPI 自動產生的互動式文件位於 `/docs`。

## 本機執行

本專案已使用 `.venv` 建立虛擬環境並安裝依賴。Windows PowerShell 可執行：

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn main:app --reload
```

開啟 <http://127.0.0.1:8000/>。

如果 PowerShell 不允許執行啟用腳本，不需要修改系統政策，直接執行：

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

在 VS Code 也可以按 `Ctrl+Shift+B` 執行「啟動 FastAPI」，或在「執行與偵錯」選擇「FastAPI：啟動與偵錯」。VS Code 已設定為自動使用 `.venv` 的 Python。

## 部署到 Render

1. 將此專案推送到 GitHub、GitLab 或 Bitbucket。
2. 在 Render 建立 **Blueprint**，連結該儲存庫。
3. Render 會讀取 `render.yaml`，自動安裝套件並啟動 API。

也可以建立 **Web Service** 並手動設定：

- Build Command：`pip install -r requirements.txt`
- Start Command：`uvicorn main:app --host 0.0.0.0 --port $PORT`
