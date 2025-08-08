from langchain_openai import ChatOpenAI
llm = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
    model="qwen/qwen3-30b-a3b-instruct-2507",
)
for chunk in llm.stream("介绍你自己"):
    print(chunk.content, end="", flush=True)
