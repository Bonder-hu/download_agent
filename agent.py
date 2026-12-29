from openai import OpenAI
import os
import sys
from dotenv import load_dotenv


load_dotenv()
print(f"当前整理的文件目录是：",os.getenv("fake_file_path"))


agent=OpenAI(
        base_url=os.getenv("base_url"),
        api_key=os.getenv("api_key"),
        )

message=[{"role":"system","content":"你是一个文件整理的助手，负责将一个杂乱的目录的文件分门别类整理"}]




