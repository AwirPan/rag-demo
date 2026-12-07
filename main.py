from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key=os.getenv("DEEPSEEK_API_KEY")
api_url="https://api.deepseek.com/chat/completions"
headers={"Authorization": "Bearer " + api_key}
questions=["内部项目代号是什么?谁是负责人?","立项日期和验收编号分别是什么？","你上一轮说的验收编号是什么？"]
knowledge_lines=open("knowledge.txt", encoding="utf-8").read().splitlines()
print(knowledge_lines)
messages=[]
payload={"model": "deepseek-flash", "messages": messages}
for question in questions:
    matched_lines = []
    for line in knowledge_lines:
        tag = line.split(" ")[0]
        if tag in question:
            matched_lines.append(line)
    print(matched_lines)
    retrieved_context = "\n".join(matched_lines)
    print(retrieved_context)
    messages.append({"role":"user","content":retrieved_context + "\n" + question})
    response=requests.post(api_url, headers=headers, json=payload)
    print(response.status_code)
    answer=response.json()["choices"][0]["message"]["content"]
    print(answer)
    messages.append({"role": "assistant", "content": answer})
print(len(messages))
