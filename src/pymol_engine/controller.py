"""
Module: PyMOL Controller
Purpose: Main controller that coordinates all PyMOL managers
Author: Jaghannathan M
Project: VoiceMol AI
"""

from src.core.logger.logger import logger

from src.pymol_engine.structure import StructureManager
from src.pymol_engine.display import DisplayManager


class PyMOLController:
    """
    Main controller for VoiceMol AI.

    This class coordinates all PyMOL managers and provides
    a single entry point for interacting with PyMOL.
    """

    def __init__(self):
        logger.info("Initializing PyMOL Controller")

        # Managers
        self.structure = StructureManager()
        self.display = DisplayManager()
