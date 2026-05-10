from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:7b-instruct-q4_0",
    temperature=0,
    streaming=True,
    num_ctx=4096,
)