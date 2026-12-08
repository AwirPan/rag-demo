from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
api_url="https://api.deepseek.com/chat/completions"
headers={"Authorization": "Bearer " + api_key}
knowledge_lines=open("knowledge.txt", encoding="utf-8").read().splitlines()
messages=[]
payload={"model": "deepseek-flash", "messages": messages}
while True:
    question = input("请输入你的问题：")
    if question == "exit":
        break
    if not question.strip():
        continue
    matched_lines = []
    for line in knowledge_lines:
        tag = line.split(" ")[0]
        if tag in question:
            matched_lines.append(line)
    if matched_lines:
        retrieved_context = "\n".join(matched_lines)
        content = retrieved_context + "\n" + question
    else:
        print("知识库未命中，本轮不带资料提问。")
        content = question
    print("模型思考中......", flush=True)
    messages.append({"role": "user", "content": content})
    response=requests.post(api_url, headers=headers, json=payload)
    if response.status_code != 200:
        print("请求失败，状态码：" + str(response.status_code))
        messages.pop()
        continue
    answer=response.json()["choices"][0]["message"]["content"]
    print(answer)
    messages.append({"role": "assistant", "content": answer})
print("本次共 " + str(len(messages) // 2) + " 轮对话。")