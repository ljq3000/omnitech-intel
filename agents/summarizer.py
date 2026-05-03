from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential
from utils.logger import logger

class SummarizerAgent:
    def __init__(self, llm: ChatOpenAI):
        self.name = "Deep Summarization Agent"
        self.llm = llm
        self.prompt = PromptTemplate(
            input_variables=["translated_text", "raw_text"],
            template="""
你是一个资深科技编辑。请根据以下完整文章（包含原始英文和中文翻译作为上下文对照），提取出一份高密度的内容摘要。

你需要同时参考原文和译文，以防翻译过程中的信息损失。这也是为什么我们要把所有上下文都传给你的原因（消耗大量 Token 以保证质量）。

原文：
{raw_text}

译文：
{translated_text}

请提取：
1. 核心论点（一句话总结）
2. 3个主要创新点/技术细节
3. 结论

输出结构化摘要：
"""
        )
        self.chain = self.prompt | self.llm

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
    def run(self, translated_text: str, raw_text: str) -> str:
        logger.info(f"[{self.name}] 正在比对中英文全文提取摘要...")
        response = self.chain.invoke({
            "translated_text": translated_text,
            "raw_text": raw_text # 携带原始上下文
        })
        logger.info(f"[{self.name}] 摘要提取完成，输出字符数: {len(response.content)}")
        return response.content
