import logging
import os
from datetime import datetime

def setup_logger():
    # 确保 logs 目录存在
    if not os.path.exists("logs"):
        os.makedirs("logs")

    # 生成带时间戳的日志文件名
    date_str = datetime.now().strftime("%Y%m%d")
    log_filename = f"logs/system_{date_str}.log"

    # 创建 logger
    logger = logging.getLogger("OmniTech")
    logger.setLevel(logging.INFO)

    # 避免重复添加 handler
    if not logger.handlers:
        # 文件 handler
        file_handler = logging.FileHandler(log_filename, encoding="utf-8")
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    return logger

logger = setup_logger()
