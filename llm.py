
# llm.py

from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0,
    num_predict=2048,
    num_ctx=8192,
    base_url="http://localhost:11434"
)

