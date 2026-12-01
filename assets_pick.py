import os

class Assets:
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        
        self.icon = os.path.join(self.base_dir, "assets", "Ordina-01.ico")
        self.logo = os.path.join(self.base_dir, "assets", "Ordina-01.png")