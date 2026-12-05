from dotenv import load_dotenv
import os
import requests
load_dotenv()
my_deepseek_api_key=os.getenv("DEEPSEEK_API_KEY")
my_deepseek_api_key_address="https://api.deepseek.com/chat/completions"
mydic={"Authorization": "Bearer " + my_deepseek_api_key}
mydalog=[{"role": "user", "content": "你好,你是什么模型"}]
myrequest={"model": "deepseek-flash", "messages": mydalog}
request1=requests.post(my_deepseek_api_key_address, headers=mydic, json=myrequest)