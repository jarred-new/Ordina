# Ordina.py
# Made by: JarredIzKool

import os
import ordina_categorizer

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_folder = os.path.join(base_dir, "test_images")
    tester = ordina_categorizer.analyze_image(os.path.join(input_folder, "DSC_0989.jpg"))
    print(tester)
