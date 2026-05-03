import os
import yaml
from datetime import datetime
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from langchain_openai import ChatOpenAI

# 导入我们的 5 个 Agent
from agents.scraper import ScraperAgent
from agents.translator import TranslatorAgent
from agents.summarizer import SummarizerAgent
from agents.analyst import AnalystAgent
from agents.reporter import ReporterAgent
from utils.logger import logger

load_dotenv()
console = Console()

def load_config():
    with open("config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def save_report(content: str):
    if not os.path.exists("outputs"):
        os.makedirs("outputs")
    date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"outputs/report_{date_str}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return filename

def main():
    logger.info("========== OmniTech Intel Pipeline Started ==========")
    console.print(Panel.fit("[bold blue]OmniTech Intel[/bold blue] - Enterprise 5-Agent Pipeline", border_style="blue"))
    
    config = load_config()

    # 初始化大模型 (根据 config.yaml 中的配置)
    llm_translator = ChatOpenAI(model_name=config["agents"]["translator"]["model"], temperature=config["agents"]["translator"]["temperature"])
    llm_summarizer = ChatOpenAI(model_name=config["agents"]["summarizer"]["model"], temperature=config["agents"]["summarizer"]["temperature"])
    llm_analyst = ChatOpenAI(model_name=config["agents"]["analyst"]["model"], temperature=config["agents"]["analyst"]["temperature"])
    llm_reporter = ChatOpenAI(model_name=config["agents"]["reporter"]["model"], temperature=config["agents"]["reporter"]["temperature"])
    
    # 实例化 Agents
    scraper = ScraperAgent()
    translator = TranslatorAgent(llm_translator)
    summarizer = SummarizerAgent(llm_summarizer)
    analyst = AnalystAgent(llm_analyst)
    reporter = ReporterAgent(llm_reporter)

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        # Step 1
        task1 = progress.add_task("[cyan]Agent 1: 正在从真实 RSS 源抓取并组装长文本...", total=None)
        scraped_data = scraper.run()
        raw_text = scraped_data["raw_text"]
        title = scraped_data["metadata"]["title"]
        progress.update(task1, completed=100)
        console.print(f"[green]✔ Agent 1 完成[/green]: 成功获取 《{title[:30]}...》\n")

        # Step 2
        task2 = progress.add_task("[cyan]Agent 2: 正在进行带有重试机制的全文本翻译...", total=None)
        translated_text = translator.run(raw_text)
        progress.update(task2, completed=100)
        console.print(f"[green]✔ Agent 2 完成[/green]: 生成翻译，消耗大量 Output Tokens。\n")

        # Step 3
        task3 = progress.add_task("[cyan]Agent 3: 结合中英双语全文进行高密度总结...", total=None)
        summary_text = summarizer.run(translated_text=translated_text, raw_text=raw_text)
        progress.update(task3, completed=100)
        console.print(f"[green]✔ Agent 3 完成[/green]: 结构化摘要提取完成。\n")

        # Step 4
        task4 = progress.add_task("[magenta]Agent 4: 交叉印证与商业分析推理...", total=None)
        analysis_text = analyst.run(summary_text=summary_text, translated_text=translated_text)
        progress.update(task4, completed=100)
        console.print(f"[green]✔ Agent 4 完成[/green]: 商业推理完成。\n")

        # Step 5
        task5 = progress.add_task("[bold yellow]Agent 5: 最终报告排版与生成...", total=None)
        final_report = reporter.run(summary_text=summary_text, analysis_text=analysis_text)
        progress.update(task5, completed=100)
        console.print(f"[green]✔ Agent 5 完成[/green]: 报告生成完毕！\n")

    # 保存报告
    saved_path = save_report(final_report)
    logger.info(f"Pipeline 执行完毕，报告已保存至 {saved_path}")

    # 打印最终结果
    console.print(Panel(final_report, title=f"[bold green]Final Intelligence Report[/bold green] (Saved to {saved_path})", border_style="green"))

if __name__ == "__main__":
    main()
