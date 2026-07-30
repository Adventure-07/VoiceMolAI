"""
Module: Camera Manager
Purpose: Handles camera and view operations in PyMOL
Author: Jaghannathan M
Project: VoiceMol AI
"""

from pymol import cmd
from src.core.logger.logger import logger


class CameraManager:
    """Handles camera and view operations."""

    def zoom(self):
        """Zoom to fit all visible objects."""
        logger.info("Zooming to fit all objects")
        cmd.zoom()

    def orient(self):
        """Orient the current selection for the best view."""
        logger.info("Orienting structure")
        cmd.orient()

    def center(self):
        """Center the current view."""
        logger.info("Centering view")
        cmd.center()

    def reset(self):
        """Reset the camera view."""
        logger.info("Resetting camera")
        cmd.reset()

    def rotate(self, axis: str = "y", angle: float = 90):
        """
        Rotate the view.

        Args:
            axis: x, y, or z
            angle: Rotation angle in degrees
        """
        logger.info(f"Rotating {angle}° around {axis}-axis")
        cmd.turn(axis, angle)

    def clip(self, near: float = 5, far: float = 5):
        """
        Adjust clipping planes.

        Args:
            near: Near clipping distance
            far: Far clipping distance
        """
        logger.info("Adjusting clipping planes")
        cmd.clip("near", near)
        cmd.clip("far", far)
