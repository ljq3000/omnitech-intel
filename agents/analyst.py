from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential
from utils.logger import logger

class AnalystAgent:
    def __init__(self, llm: ChatOpenAI):
        self.name = "Cross-Reference & Business Analyst Agent"
        self.llm = llm
        self.prompt = PromptTemplate(
            input_variables=["summary_text", "translated_text"],
            template="""
你是一个商业与技术战略分析师。你需要对以下技术文章进行落地可行性和商业价值分析。

由于多智能体架构的特性，你不仅收到了初步摘要，还收到了完整的中文翻译件，以进行深度交叉印证（Cross-Reference）。请仔细阅读所有的长文本上下文。

【摘要传入】：
{summary_text}

【完整翻译上下文传入】：
{translated_text}

请分析：
1. 这项技术如果落地，可能颠覆哪些现有行业？
2. 在工程实现上，最大的瓶颈可能是什么？
3. 给企业 CTO 的一句话建议。
"""
        )
        self.chain = self.prompt | self.llm

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
    def run(self, summary_text: str, translated_text: str) -> str:
        logger.info(f"[{self.name}] 正在进行大规模交叉验证分析...")
        response = self.chain.invoke({
            "summary_text": summary_text,
            "translated_text": translated_text
        })
        logger.info(f"[{self.name}] 分析完成，输出字符数: {len(response.content)}")
        return response.content
