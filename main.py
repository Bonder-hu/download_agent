from agent import ask_llm


messages=[{"role":"system","content":"你是一个文件整理的助手，负责将一个杂乱的目录的文件分门别类整理"}]
message=input("请输出你要问的问题:")

messages.append({"role":"user","content":message})

print(ask_llm(message))