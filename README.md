# QRC (Qt Resource Collection) Generator

A lightweight, dependency-free Python script to autogenerate an `Assets.qrc` file from the full contents of one or more directory trees. This tool simplifies the process of bundling assets (like icons, images, and QML files) for Qt applications.

## ✨ Features

* **Multi-Directory Support:** Scan multiple directories at once and group them under a single root prefix.
* **Smart Pathing:** Automatically converts Windows backslashes (`\`) to forward slashes (`/`) as required by the Qt resource system.
* **Exclusion Patterns:** Exclude specific files or file types using standard glob patterns (e.g., `.gitignore`, `*.tmp`).
* **Zero Dependencies:** Built entirely using Python's standard library (`os`, `argparse`, `fnmatch`, `re`).

## 📁 Filename Reference

* **Main Script:** `qrc_gen.py`
* **Output File:** `Assets.qrc` (Generated in the current working directory)

## 🚀 How to Use

Run the script from your terminal, providing the directory or directories you want to scan.

**Basic Usage (Single Directory):**
```bash
python qrc_gen.py ./Images
```

Multiple Directories:

```bash
python qrc_gen.py ./Icons ./Images ./QML
```

## 🎯 Expected Result
Upon successful execution, the terminal will output:
Successfully generated Assets.qrc

An Assets.qrc file will be created in your root directory with the following XML structure:

XML
<RCC version="1.0">
    <qresource prefix="/">
        <file>Images/logo.png</file>
        <file>Icons/home.svg</file>
    </qresource>
</RCC>

You can then compile this resource file into your Qt project using rcc or directly via your CMakeLists.txt / .pro file.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to open a Pull Request if you want to add features like custom prefixes or dynamic output filenames.

## 📄 License

MIT License

Copyright (c) 2026 Tsaqif Mukhayyar

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.