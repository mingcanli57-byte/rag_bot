# chains/llm_chain_demo.py


from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from llms.openrouter_qwen import llm

# 定义 Prompt 模板
translation_prompt = PromptTemplate(
    input_variables=["text", "target_language"],
    template="请将以下内容翻译成{target_language}：\n\n{text}"
)

# 构建 LLMChain
translation_chain = LLMChain(llm=llm, prompt=translation_prompt)

def translate(text: str, target_language: str) -> str:
    """
    将输入文本翻译成指定语言
    :param text: 原文（任意语言）
    :param target_language: 目标语言（例如 '中文', '英文', '法语', '日语' 等）
    """
    return translation_chain.run(text=text, target_language=target_language)




