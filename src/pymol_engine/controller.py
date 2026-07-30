"""
Module: PyMOL Controller
Purpose: Main controller that coordinates all PyMOL managers
Author: Jaghannathan M
Project: VoiceMol AI
"""

from src.core.logger.logger import logger

from src.pymol_engine.structure import StructureManager
from src.pymol_engine.display import DisplayManager
from src.pymol_engine.camera import CameraManager


class PyMOLController:
    """
    Main controller for VoiceMol AI.

    Coordinates all PyMOL manager modules.
    """

    def __init__(self):
        logger.info("Initializing PyMOL Controller")

        self.structure = StructureManager()
        self.display = DisplayManager()
        self.camera = CameraManager()
