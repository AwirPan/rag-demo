from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
api_url="https://api.deepseek.com/chat/completions"
headers={"Authorization": "Bearer " + api_key}
context="内部项目代号 蓝隼-7，负责人 周砚，立项日期 2027 年 3 月 14 日，验收编号 YS-8842。"
messages=[{"role": "user", "content": context+" 内部项目代号是什么?谁是负责人"}]
payload={"model": "deepseek-flash", "messages": messages}
response=requests.post(api_url, headers=headers, json=payload)
print(response.status_code)
print(response.json()["choices"][0]["message"]["content"])