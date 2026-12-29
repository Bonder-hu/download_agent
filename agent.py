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



def ask_llm(prompt:str):
    response=agent.responses.create(
        model=os.getenv("model"),
        input=prompt
    )
    return response.output_text


