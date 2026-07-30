"""
Module: Logger
Purpose: Central logging for VoiceMol AI
Author: Jaghannathan M
Project: VoiceMol AI
"""

from loguru import logger
import sys

logger.remove()

logger.add(
    sys.stdout,
    level="INFO",
    format="<green>{time:HH:mm:ss}</green> | "
           "<level>{level}</level> | "
           "<cyan>{message}</cyan>"
)

__all__ = ["logger"]
