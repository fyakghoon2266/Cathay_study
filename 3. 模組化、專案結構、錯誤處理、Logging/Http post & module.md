# 第 3 堂：模組化、專案結構、錯誤處理、Logging（1 小時）

> 對象：已完成 class / OOP / 基本結構的新進工程師  
> 時長：60 分（講解 30 分 + 實作 30 分）  
> 主題：如何讓程式「不糊在一起」、容易維護、容易擴充、容易除錯

---

# 🎯 本堂課目標

完成本堂課後，要能：

1. 理解「模組化」與「專案結構」為什麼重要。  
2. 分辨 *script style* vs *modular style* 程式設計。  
3. 建立基本的 Python 專案目錄（src layout）。  
4. 使用 custom exception 做乾淨的錯誤處理。  
5. 使用 `logging` 取代 `print()`，並知道 log level 的用途。  
6. 寫出一個「可維護 / 可擴充」的小型專案架構。

---

# 📚 30 分鐘講解內容

---

## 1. Script Style vs Modular Style（5 分鐘）

### 壞例子：Script style（全部糊在一起）

```python
# bad_script.py

import requests

url = "https://api.example.com/data"

resp = requests.get(url)
if resp.status_code == 200:
    data = resp.json()
    print("資料長這樣：", data)
else:
    print("出錯了", resp.text)
```

問題：

1. 無法重複使用

2. 沒有分層：API 呼叫、資料處理、列印混在一起

3. 無法測試

4. 換 API URL 要改 code

5. 想做錯誤處理會變成 if-else 地獄

## 2. Modular Style（10 分鐘）

我們把程式拆成模組（modules），每個負責自己的工作。

🧱 專案結構（src layout）

推薦使用：

```css
my_project/
│
├── src/
│   └── my_project/
│       ├── __init__.py
│       ├── api.py
│       ├── service.py
│       ├── exceptions.py
│       └── main.py
│
└── pyproject.toml or requirements.txt

```

- api.py：負責與外部 API 溝通

- service.py：內部邏輯（資料處理）

- exceptions.py：統一錯誤型別

- main.py：入口點（指揮信息流程）

範例架構

**exceptions.py**

```python
class ExternalAPIError(Exception):
    """外部 API 呼叫失敗"""
    pass
```

**api.py**

```python
import requests
from .exceptions import ExternalAPIError

def fetch_data(url: str):
    resp = requests.get(url, timeout=5)
    if resp.status_code != 200:
        raise ExternalAPIError(f"API error: {resp.status_code}")
    return resp.json()
```

**service.py**

```python
def transform(data: dict):
    return {
        "count": len(data),
        "keys": list(data.keys())
    }
```

**main.py**

```python
import logging
from .api import fetch_data
from .service import transform

logger = logging.getLogger(__name__)

def run():
    url = "https://api.example.com/data"
    logger.info(f"Fetching data from {url}")

    data = fetch_data(url)
    result = transform(data)

    logger.info("Transform result:")
    logger.info(result)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    run()
```

## 3. 模組化原則
### 3.1 Single Responsibility（單一職責）

- api.py：只負責 API。

- service.py：只負責業務邏輯。

- exceptions.py：只負責錯誤型別。

- main.py：負責 orchestration。

### 3.2 Clean Dependency Flow（乾淨依賴）

- ❌ main → service ↔ api
- ⭕ main → service → api
- ⭕ main → service
- ⭕ main → api

### 3.3 Magic number / string 不寫死

- URL、timeout、常數
→ 放在 config，例如 YAML、.env 或 constant.py

4. 錯誤處理（10 分鐘）

壞例子：完全不處理

```python
resp = requests.get(url)
data = resp.json()   # resp 不是 200 就炸
```

壞例子：到處用 try/except

```python
try:
    resp = requests.get(url)
except:
    print("錯誤！")
```

好例子：使用自訂例外類別（custom exception）

**exceptions.py**

```python
class ExternalAPIError(Exception): pass
class InvalidResponseError(Exception): pass
```

**api.py**

```python
def fetch_data(url: str):
    try:
        resp = requests.get(url, timeout=5)
    except requests.RequestException as e:
        raise ExternalAPIError(f"Network error: {e}")

    if resp.status_code != 200:
        raise ExternalAPIError(f"HTTP error {resp.status_code}")

    try:
        data = resp.json()
    except ValueError:
        raise InvalidResponseError("JSON parse error")

    return data
```

這樣錯誤會隨著功能分類，而不像亂碼堆。

## 5. Logging（10 分鐘）
為什麼不用 print()？

- print 不能設定等級（info / warning / error）

- print 無法關閉（log 可以配置）

- print 沒 timestamp / module name

- 多 container、多服務時便難以追蹤

- print 不能寫入檔案、不能給監控系統收集

正確使用 logging:

```python
import logging

logger = logging.getLogger(__name__)
```

在 main.py 中設定 logging：

```python
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
```

Log level 最重要的 5 種：

| Level    | 用在…              |
| -------- | ---------------- |
| DEBUG    | 開發細節、資料內容        |
| INFO     | 正常流程（啟動、結束、重要節點） |
| WARNING  | 可接受但不正常          |
| ERROR    | 錯誤但程式還能跑         |
| CRITICAL | 重大錯誤，可能要立刻終止     |


範例：

```python
logger.debug("內部資料：%s", data)
logger.info("開始處理")
logger.warning("API 回傳值缺欄位")
logger.error("API 呼叫失敗")
```

## 補充教材：用 `requests` 發出 HTTP(S) GET / POST 請求

> 建議放在第 3 堂課的前半段，讓新人先知道「怎麼打 API」，後面再教模組化與錯誤處理。

---

### 0. 安裝 `requests`

如果環境還沒裝：

```bash
pip install requests
# 或公司環境用 uv / poetry / pipenv 等都可以
```

Python 檔案中先匯入：

```python
import requests
```

## 1. 基本概念：一個 HTTP 請求長什麼樣？

一個最基本的 HTTP(s) 請求大概包含：

- URL：要打到哪一個服務

- HTTP 方法：GET / POST / PUT / DELETE …

- 資料：query string / body（JSON、form...）

- 標頭（headers）：像是 Content-Type、Authorization 等

- 回應（response）：

- status_code（例如 200 / 400 / 500）

- body（JSON / HTML / 純文字）

requests 套件就是幫你把這些事情變得好寫。

## 2. 最簡單的 GET 請求（只讀取資料）

```python
import requests

url = "https://httpbin.org/get"

resp = requests.get(url)

print("狀態碼:", resp.status_code)
print("回應原始文字:")
print(resp.text)          # 字串

# 如果 API 回傳 JSON，可以這樣解析：
data = resp.json()        # 轉成 Python dict
print("解析後的 JSON:")
print(data)
```

重點：

- requests.get(url) 回傳 Response 物件

- resp.status_code 看 HTTP 狀態

- resp.text 是原始字串

- resp.json() 幫你把 JSON parse 成 Python 資料結構


## 3. 發出 HTTPS POST 請求（JSON body）

大多數現代 API 會用「POST + JSON body」，例如：

- LLM API

- 登入 / 建立資源 API（/login、/orders）

以下是最常用的 pattern：

```python
import requests

url = "https://httpbin.org/post"

payload = {
    "username": "alice",
    "password": "secret",
}

# 建議使用 json= 參數，requests 會自動幫你：
# - 把 dict 轉成 JSON 字串
# - 設定 Content-Type: application/json
resp = requests.post(url, json=payload)

print("狀態碼:", resp.status_code)
print("回應 JSON:")
print(resp.json())

```

### 3.1 和 data= 差別

- json=payload → 自動轉成 JSON，Content-Type: application/json

- data=payload → 預設會用 form（application/x-www-form-urlencoded）或原始字串，視內容而定

例如：

```python
# form 提交
resp = requests.post(url, data={"a": "1", "b": "2"})
```

多數現代 REST / LLM / Microservice API 比較偏向用 json=。

## 4. 加上 Headers（常見是 Authorization）

很多內部 / 外部 API 要帶 token(護欄就是這樣設計的)：

```python
import requests

url = "https://example.com/api/v1/resource"
api_key = "YOUR_API_KEY"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",  # 如果你用 json=payload 可以不用自己寫
}

payload = {"foo": "bar"}

resp = requests.post(url, json=payload, headers=headers, timeout=10)

print(resp.status_code)
print(resp.json())

```

重點：

- headers 是一個 dict

- 常見 header：Authorization、Content-Type、Accept

- timeout 很重要，避免 request 卡死

## 5. 錯誤處理的基本寫法（簡單版）

最低限度要做的：

- 設定 timeout

- 檢查 status_code

- 解析 JSON 時要考慮 parse 失敗

```python
import requests

url = "https://httpbin.org/status/500"  # 故意放一個會回 500 的 URL

try:
    resp = requests.post(url, json={"foo": "bar"}, timeout=5)
except requests.RequestException as e:
    print("網路層錯誤（DNS、連線失敗、timeout 等）：", e)
else:
    if resp.status_code != 200:
        print("API 回傳非 200 狀態碼:", resp.status_code)
        print("回應內容:", resp.text)
    else:
        try:
            data = resp.json()
        except ValueError:
            print("JSON 解析失敗，原始內容:", resp.text)
        else:
            print("成功解析 JSON:", data)

```

這一段之後可以重構成main中的：

- api.py → 專門負責 requests 呼叫

- exceptions.py → 放 custom exception

- service.py → 處理解析後的 data

## 6. 把 POST request 與「模組化」結合的簡單示範

假設你現在要打某個 LLM API（假的 URL），payload 包含 prompt，header 要帶 API key。

**llm_client.py**

```python
import requests

class LLMClient:
    def __init__(self, base_url: str, api_key: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    def generate(self, prompt: str) -> str:
        url = f"{self.base_url}/v1/generate"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 128,
        }

        resp = requests.post(url, json=payload, headers=headers, timeout=self.timeout)

        if resp.status_code != 200:
            raise RuntimeError(f"LLM API error: {resp.status_code}, body={resp.text}")

        data = resp.json()
        # 假設 API 回傳格式是 {"text": "..."}：
        return data["text"]
```

使用方式（例如 main.py）

```python
from llm_client import LLMClient

client = LLMClient(
    base_url="https://llm.example.com",
    api_key="sk-xxxxx",
)

answer = client.generate("Hello, how are you?")
print(answer)

```

# 練習看看:

1. 請用 requests.get() 打 https://httpbin.org/get，觀察：

- status_code

- headers

- json() 的內容

2. 請用 requests.post() 打 https://httpbin.org/post，傳：

- json={"name": "alice", "age": 20}

- 檢查回傳中的 json 欄位是否跟你送的一樣

3. 試著在請求中加入一個假的 Authorization header，觀察在 https://httpbin.org/anything 中 server 收到的 headers。


# 30 分鐘實作：模組化 + logging + 錯誤處理

題目：打造一個「氣象 API 查詢工具」
API URL（免費 JSON）

使用這個 API：

```bash
https://api.open-meteo.com/v1/forecast?latitude=25.03&longitude=121.56&hourly=temperature_2m
```

規格（請按順序完成）

(1) 建立專案結構：

```css
weather_app/
  ├── src/
  │   └── weather/
  │       ├── api.py
  │       ├── service.py
  │       ├── exceptions.py
  │       └── main.py
  └── pyproject.toml or requirements.txt（可空白）
```

(2) api.py

- 函式：get_weather(url: str) -> dict

- 功能：呼叫 API

- 狀況：

    - 200 → 回傳 JSON

    - 其他 → raise ExternalAPIError


3) service.py

- 函式：extract_today_temperature(data: dict) -> list[float]

- 回傳今天所有 temperature_2m 的 list

(4) exceptions.py

```python
class ExternalAPIError(Exception): pass
class InvalidResponseError(Exception): pass
```

(5) main.py

- logging 設定

- workflow：

    1. 呼叫 api

    2. 呼叫 service

    3. log 結果


參考解答

**exceptions.py**

```python
class ExternalAPIError(Exception):
    """外部 API 呼叫失敗"""
    pass

class InvalidResponseError(Exception):
    """資料解析錯誤"""
    pass
```

**api.py**

```python
import requests
from .exceptions import ExternalAPIError, InvalidResponseError

def get_weather(url: str) -> dict:
    try:
        resp = requests.get(url, timeout=5)
    except requests.RequestException as e:
        raise ExternalAPIError(f"Network error: {e}")

    if resp.status_code != 200:
        raise ExternalAPIError(f"HTTP error {resp.status_code}")

    try:
        data = resp.json()
    except ValueError:
        raise InvalidResponseError("JSON parse failed")

    return data
```

**service.py**

```python
from datetime import datetime

def extract_today_temperature(data: dict):
    hourly = data.get("hourly", {})
    temps = hourly.get("temperature_2m", [])
    times = hourly.get("time", [])

    today = datetime.utcnow().date().isoformat()

    result = []
    for t, temp in zip(times, temps):
        if t.startswith(today):
            result.append(temp)

    return result
```

**main.py**

```python
import logging
from .api import get_weather
from .service import extract_today_temperature

logger = logging.getLogger(__name__)

def run():
    url = "https://api.open-meteo.com/v1/forecast?latitude=25.03&longitude=121.56&hourly=temperature_2m"
    logger.info(f"Fetching weather from {url}")

    data = get_weather(url)
    temps = extract_today_temperature(data)

    logger.info("Today's temperatures:")
    logger.info(temps)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )
    run()
```

小結（本堂課重點）

1. Python 專案不要全部糊在 script 裡。

2. 使用 src layout 讓 module 好管理。

3. 錯誤處理要分類，不要 try/except 到處亂撒。

4. logging 遠比 print 專業、可維運、可 debug。

5. main.py 應該短而乾淨（orchestration）。

6. 這是進到「Docker 化」、「API 化」前必備技能。