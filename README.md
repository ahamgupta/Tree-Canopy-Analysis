# 🌳 Tree Canopy Analysis

## Project Overview
Tree Canopy Analysis is a web-based application developed using Python and Flask. It allows users to upload tree images and analyze them to estimate the number of trees and canopy information.

## Features
- Upload tree images.
- Preview uploaded images.
- Analyze images using DeepForest.
- Detect and count trees.
- Display tree analysis results.
- Simple and user-friendly interface.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- DeepForest
- OpenCV
- NumPy
- Pillow

## Project Structure
```text
Tree-Canopy-Analysis/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── README.md
```

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/ahamgupta/Tree-Canopy-Analysis.git
```

### 2. Open Project Folder
```bash
cd Tree-Canopy-Analysis
```

### 3. Create Virtual Environment
```bash
python -m venv venv
```

### 4. Activate Virtual Environment (Windows)
```bash
venv\Scripts\activate
```

### 5. Install Required Libraries
```bash
pip install flask opencv-python numpy pillow deepforest
```

### 6. Run the Application
```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000/

## Project Objective
The main objective of this project is to use computer vision and deep learning techniques to identify trees in images and provide useful tree analysis information.

## Author
**Aham Gupta**

GitHub: https://github.com/ahamgupta
