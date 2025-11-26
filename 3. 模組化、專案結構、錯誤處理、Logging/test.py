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