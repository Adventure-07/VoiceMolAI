"""
Test: PyMOL Controller
Purpose: Test Structure, Display, and Camera managers
"""

from src.pymol_engine.controller import PyMOLController


def main():
    controller = PyMOLController()

    controller.structure.fetch("1LYZ")

    controller.display.cartoon()
    controller.display.color_chain("A", "cyan")
    controller.display.background("white")

    controller.camera.zoom()
    controller.camera.orient()
    controller.camera.rotate("y", 90)

    print("Loaded objects:", controller.structure.list_objects())


if __name__ == "__main__":
    main()
