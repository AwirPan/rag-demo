from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
api_url="https://api.deepseek.com/chat/completions"
headers={"Authorization": "Bearer " + api_key}
question=input("请输入你的问题：")
messages=[]
payload={"model": "deepseek-flash", "messages": messages}
while question!="exit":
    print("模型思考中......",flush=True)
    messages.append({"role":"user","content":question})
    response=requests.post(api_url, headers=headers, json=payload)
    answer=response.json()["choices"][0]["message"]["content"]
    print(answer)
    messages.append({"role": "assistant", "content": answer})
    question=input("请输入你的问题：")