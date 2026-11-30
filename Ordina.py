# Ordina.py
# Made by: JarredIzKool

import ordina_categorizer
import ordina_gui


def sort_images(settings):
    categorizer = ordina_categorizer.OrdinaCategorizer(
        settings["input_folder"],
        settings["output_folder"],
        settings["categories"],
    )
    return categorizer.categorize_images()

if __name__ == "__main__":
    gui = ordina_gui.OrdinaGUI()
    
    def open_categorize1():
        ordina_gui.CategorizeOne(
            gui,
            on_sort=sort_images,
            input_folder=ordina_categorizer.INPUT_FOLDER,
            output_folder=ordina_categorizer.OUTPUT_FOLDER,
            categories=ordina_categorizer.CATEGORIES,
        )
    
    gui.categorize_button1.config(command=open_categorize1)
    
    gui.mainloop()
    