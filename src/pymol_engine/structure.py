"""
Module: Structure Manager
Purpose: Handles loading and managing molecular structures
Author: Jaghannathan M
Project: VoiceMol AI
"""

from pymol import cmd
from src.core.logger.logger import logger


class StructureManager:
    """Handles molecular structure operations."""

    def fetch(self, pdb_id: str):
        """
        Fetch a structure directly from the Protein Data Bank (PDB).

        Args:
            pdb_id (str): PDB accession ID (e.g., '1LYZ')
        """
        logger.info(f"Fetching PDB: {pdb_id}")
        cmd.fetch(pdb_id)

    def load(self, filename: str):
        """
        Load a local structure file.

        Args:
            filename (str): Path to PDB/CIF file
        """
        logger.info(f"Loading structure: {filename}")
        cmd.load(filename)

    def save(self, filename: str):
        """
        Save the current structure or session.

        Args:
            filename (str): Output filename (.pdb, .cif, .pse)
        """
        logger.info(f"Saving structure: {filename}")
        cmd.save(filename)

    def delete(self, object_name: str):
        """
        Delete a specific object.

        Args:
            object_name (str): Object name in PyMOL
        """
        logger.info(f"Deleting object: {object_name}")
        cmd.delete(object_name)

    def delete_all(self):
        """Delete all loaded objects."""
        logger.info("Deleting all loaded structures")
        cmd.delete("all")

    def list_objects(self):
        """
        Return all loaded object names.

        Returns:
            list: List of object names
        """
        objects = cmd.get_object_list()
        logger.info(f"Loaded objects: {objects}")
        return objects
