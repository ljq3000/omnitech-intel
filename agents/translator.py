from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential
from utils.logger import logger

class TranslatorAgent:
    def __init__(self, llm: ChatOpenAI):
        self.name = "Translation & Context Alignment Agent"
        self.llm = llm
        self.prompt = PromptTemplate(
            input_variables=["raw_text"],
            template="""
你是一个专业的技术文档翻译专家。请将以下长篇技术/学术文章翻译成流畅的中文。
在翻译过程中，请保留核心技术术语的英文原文（在括号内标注），并确保上下文逻辑的连贯性。

原始文本：
----------------
{raw_text}
----------------

请输出完整的高质量中文翻译：
"""
        )
        self.chain = self.prompt | self.llm

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
    def run(self, raw_text: str) -> str:
        logger.info(f"[{self.name}] 开始大片段翻译任务...")
        response = self.chain.invoke({"raw_text": raw_text})
        logger.info(f"[{self.name}] 翻译完成，生成字符数: {len(response.content)}")
        return response.content
