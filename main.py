from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
api_url="https://api.deepseek.com/chat/completions"
headers={"Authorization": "Bearer " + api_key}
context=open("knowledge.txt", encoding="utf-8").read()
messages=[{"role": "user", "content": context+" 内部项目代号是什么?谁是负责人"}]
payload={"model": "deepseek-flash", "messages": messages}
response=requests.post(api_url, headers=headers, json=payload)
print(response.status_code)
answer=response.json()["choices"][0]["message"]["content"]
print(answer)
messages.append({"role": "assistant", "content": answer})
messages.append({"role": "user", "content": "立项日期和验收编号分别是什么？"})
response=requests.post(api_url,headers=headers,json=payload)
print(response.status_code)
answer=response.json()["choices"][0]["message"]["content"]
print(answer)
messages.append({"role": "assistant", "content": answer})
messages.append({"role": "user", "content": "你上一轮说的验收编号是什么？"})
response=requests.post(api_url,headers=headers,json=payload)
print(response.status_code)
answer=response.json()["choices"][0]["message"]["content"]
print(answer)
messages.append({"role": "assistant", "content": answer})
print(len(messages))