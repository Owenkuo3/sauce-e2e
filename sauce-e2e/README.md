# SauceDemo E2E with Playwright + Pytest

## 測試內容
- 正向：登入 → 加入購物車 → 結帳 Overview 頁
- 負向：錯誤密碼登入顯示錯誤訊息

## 快速開始
```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest pytest-playwright pytest-html
python -m playwright install chromium
pytest --html=report.html --self-contained-html
