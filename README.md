<h1 align="center"><img alt="Ordina" src="assets/Ordina-01.png"></h1>

<p align="center">
  <img alt="Github top language" src="https://img.shields.io/github/languages/top/jarred-new/Ordina?color=56BEB8">
  <img alt="Github language count" src="https://img.shields.io/github/languages/count/jarred-new/Ordina?color=56BEB8">
  <img alt="Repository size" src="https://img.shields.io/github/repo-size/jarred-new/Ordina?color=56BEB8">
  <img alt="License" src="https://img.shields.io/github/license/jarred-new/Ordina?color=56BEB8">
</p>

<p align="center">
  <a href="#dart-about">About</a> &#xa0; | &#xa0; 
  <a href="#sparkles-features">Features</a> &#xa0; | &#xa0;
  <a href="#rocket-technologies">Technologies</a> &#xa0; | &#xa0;
  <a href="#memo-requirements">Requirements</a> &#xa0; | &#xa0;
  <a href="#rocket-starting">Starting</a> &#xa0; | &#xa0;
  <a href="#memo-license">License</a> &#xa0; | &#xa0;
  <a href="https://github.com/jarred-new" target="_blank">Author</a>
</p>

<br>

## :dart: About ##

Ordina is an AI-powered sorting and categorizing tool for photographers. Powered by OpenCV and TensorFlow. You can work offline but when starting this app, but you need to turn on your internet as TensorFlow may need internet to download ***MobileNetV2 ImageNet weights*** that are ready to be cached into your device.

## :sparkles: Features ##

* Sorts a single directory full of RAW/JPEG images into an organized folders of your shots.
* Examining the images by creating a report.
* Detects each features, objects, and subjects by OpenCV.

## :rocket: Technologies ##

The following tools were used in this project:

- [opencv](https://opencv.org/)
- [numpy](https://numpy.org/)
- [tensorflow](https://www.tensorflow.org/)
- [onnxruntime](https://onnxruntime.ai/)
- [python-docx](https://python-docx.readthedocs.io/en/latest/)
- [reportlab](https://www.reportlab.com/)
- [rawpy](https://pypi.org/project/rawpy/)

## :memo: Requirements ##

* Python 3.11
* Windows 7 (x64) or later
* NVIDIA GPU (optional, for faster inference)
* Microsoft Visual C++ Redistributable for Visual Studio 2015, 2017, and 2019 (x64) - [Download](https://aka.ms/vs/17/release/vc_redist.x64.exe)
* Minimum disk storage of 2-5 GB

## :rocket: Starting ##

```bash
git clone https://github.com/jarred-new/Ordina.git

cd Ordina

python -m pip install -r requirements.txt

python Ordina.py
```

The GUI's **Categorize Images and Sort** option lets you choose an images folder
and an output folder, then add or edit categories and their comma-separated
object names/keywords. The detector matches those keywords against its image
predictions. Click **Sort images** to copy recognized images into category
subfolders in the output folder. The defaults are `images` and `categorized`.
Camera RAW files are supported through `rawpy`, including common formats such
as CR2, CR3, NEF, ARW, DNG, RAF, ORF, and RW2.

The **Categorize Images and Print Labels** option analyzes the same images and
exports a document containing each filename, detected category, predicted
object, and confidence. Choose PDF, Word (`.docx`), or plain text (`.txt`), then
select the output path.

*Note: Categorization might not be accurate. For problems please contact reyesgavinjarred@gmail.com or create an Issue in the Issue tab of this repository.*

## :memo: License ##

This project is under license from **GPL v3**. For more details, see the [LICENSE](LICENSE.txt) file.


Made with ❤Love❤ by <a href="https://github.com/jarred-new" target="_blank">JarredIzKool</a>

&#xa0;

<a href="#top">Back to top</a>
