# tests/test_llm_chain.py
# 文件：chains/llm_chain_demo.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


def translate(text, target_language: str) -> str:
    """
    将输入文本翻译成指定语言
    :param text: 原文（任意语言）
    :param target_language: 目标语言（例如 '中文', '英文', '法语', '日语' 等）
    """
    from llms.openrouter_qwen import llm
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain

    # 定义 Prompt 模板
    translation_prompt = PromptTemplate(
        input_variables=["text", "target_language"],
        template="请将以下内容翻译成{target_language}：\n\n{text}"
    )

    # 构建 LLMChain
    translation_chain = LLMChain(llm=llm, prompt=translation_prompt)

    return translation_chain.run(text=text, target_language=target_language)

from chains.llm_chain_demo import translate

if __name__ == "__main__":
    text = "LangChain は、LLM を利用したアプリケーションを構築するための強力なフレームワークです。"
    target_language = "中文"  # 定义目标语言
    print("📝 原文：", text)
    print("🌐 翻译：", translate(text, target_language))
