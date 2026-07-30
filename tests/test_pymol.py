"""
Test: PyMOL Controller
Purpose: Test the StructureManager and DisplayManager
"""

from src.pymol_engine.controller import PyMOLController


def main():
    controller = PyMOLController()

    # Fetch protein from PDB
    controller.structure.fetch("1LYZ")

    # Display options
    controller.display.cartoon()
    controller.display.color_chain("A", "cyan")
    controller.display.background("white")

    # Print loaded objects
    objects = controller.structure.list_objects()
    print(f"Loaded objects: {objects}")


if __name__ == "__main__":
    main()
