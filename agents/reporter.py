from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential
from utils.logger import logger

class ReporterAgent:
    def __init__(self, llm: ChatOpenAI):
        self.name = "Final Report Generation Agent"
        self.llm = llm
        self.prompt = PromptTemplate(
            input_variables=["summary_text", "analysis_text"],
            template="""
你是一个高级主编。你需要将前面 Agent 处理的所有精华内容，打包成一份专业的《每日科技情报深度简报》。

要求排版极为精美，使用 Markdown 格式。包含标题、导语、核心内容、商业分析和编者按。

输入材料 1 (摘要):
{summary_text}

输入材料 2 (分析):
{analysis_text}

请生成最终的 Markdown 报告：
"""
        )
        self.chain = self.prompt | self.llm

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
    def run(self, summary_text: str, analysis_text: str) -> str:
        logger.info(f"[{self.name}] 正在排版和生成最终 Markdown 报告...")
        response = self.chain.invoke({
            "summary_text": summary_text,
            "analysis_text": analysis_text
        })
        logger.info(f"[{self.name}] 报告生成成功，输出字符数: {len(response.content)}")
        return response.content
