import os

class TestImages:
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        
        self.img1 = os.path.join(self.base_dir, "test_images", "DSC_0989.jpg")
        self.img2 = os.path.join(self.base_dir, "test_images", "DSC_4196.JPG")
        self.img3 = os.path.join(self.base_dir, "test_images", "DSC_4834.JPG")
        self.img4 = os.path.join(self.base_dir, "test_images", "DSC_4920.JPG")
        