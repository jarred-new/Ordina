# Ordina.py
# Made by: JarredIzKool

import os
import ordina_categorizer
import ordina_gui

import test_image

if __name__ == "__main__":
    imgs = test_image.TestImages()
    #ordina_categorizer.analyze_image(imgs.img1) # img1 test
    #ordina_categorizer.analyze_image(imgs.img2) # img2 test
    #ordina_categorizer.analyze_image(imgs.img3) # img3 test
    #ordina_categorizer.analyze_image(imgs.img4) # img4 test
    
    _c1 = None
    gui = ordina_gui.OrdinaGUI()
    
    def open_categorize1():
        _c1 = ordina_gui.CategorizeOne(None)
    
    gui.categorize_button1.config(command=open_categorize1)
    
    gui.mainloop()
    