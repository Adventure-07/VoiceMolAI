"""
Module: Display Manager
Purpose: Handles molecular visualization
Author: Jaghannathan M
Project: VoiceMol AI
"""

from pymol import cmd
from src.core.logger.logger import logger


class DisplayManager:
    """Handles molecular visualization."""

    def cartoon(self):
        logger.info("Showing cartoon representation")
        cmd.show("cartoon")

    def surface(self):
        logger.info("Showing surface representation")
        cmd.show("surface")

    def sticks(self):
        logger.info("Showing sticks representation")
        cmd.show("sticks")

    def spheres(self):
        logger.info("Showing spheres representation")
        cmd.show("spheres")

    def lines(self):
        logger.info("Showing lines representation")
        cmd.show("lines")

    def hide(self):
        logger.info("Hiding all representations")
        cmd.hide("everything")

    def show_all(self):
        logger.info("Showing everything")
        cmd.show("everything")

    def color_chain(self, chain: str, color: str):
        logger.info(f"Coloring chain {chain} with {color}")
        cmd.color(color, f"chain {chain}")

    def color_object(self, object_name: str, color: str):
        logger.info(f"Coloring object {object_name} with {color}")
        cmd.color(color, object_name)

    def background(self, color: str = "white"):
        logger.info(f"Changing background to {color}")
        cmd.bg_color(color)
