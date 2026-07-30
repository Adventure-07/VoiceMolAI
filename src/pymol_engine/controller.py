"""
Module: PyMOL Controller
Purpose: Central interface for communicating with PyMOL
Author: Jaghannathan M
Project: VoiceMol AI
"""

from pymol import cmd
from src.core.logger.logger import logger


class PyMOLController:
    """Controls PyMOL operations."""

    def __init__(self):
        logger.info("Initializing PyMOL Controller")

    def fetch_pdb(self, pdb_id: str):
        """Fetch a protein structure from the PDB."""
        logger.info(f"Fetching PDB: {pdb_id}")
        cmd.fetch(pdb_id)

    def show_cartoon(self):
        """Display cartoon representation."""
        logger.info("Displaying cartoon representation")
        cmd.show("cartoon")

    def color_chain(self, chain: str, color: str):
        """Color a specific chain."""
        logger.info(f"Coloring chain {chain} with {color}")
        cmd.color(color, f"chain {chain}")

    def zoom(self):
        """Zoom to all loaded objects."""
        logger.info("Zooming to loaded structure")
        cmd.zoom()

    def save_image(self, filename: str):
        """Save the current PyMOL view as a PNG image."""
        logger.info(f"Saving image: {filename}")
        cmd.png(filename, ray=1)
