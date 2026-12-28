import os
import shutil

# Flour-dusted robot proudly holding a giant lopsided loaf, no text.
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
