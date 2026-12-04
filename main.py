from dotenv import load_dotenv
import os
load_dotenv()
my_deepseek_api_key=os.getenv("DEEPSEEK_API_KEY")
my_deepseek_api_key_address="https://api.deepseek.com/chat/completions"