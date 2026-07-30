from src.pymol_engine.controller import PyMOLController

controller = PyMOLController()

controller.fetch_pdb("1LYZ")
controller.show_cartoon()
controller.color_chain("A", "cyan")
controller.zoom()
controller.save_image("1lyz.png")

print("VoiceMol AI test completed successfully!")
