from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
api_url="https://api.deepseek.com/chat/completions"
headers={"Authorization": "Bearer " + api_key}
messages=[{"role": "user", "content": "你好,你是什么模型"}]
payload={"model": "deepseek-flash", "messages": messages}
response=requests.post(api_url, headers=headers, json=payload)
print(response.status_code)
print(response.json()["choices"][0]["message"]["content"])