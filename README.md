# 🚀 Full-Stack AI/ML Engineering

A personal collection of notebooks, guides, and projects built while learning machine learning and deep learning — from exploratory data analysis and classical ML through neural networks, NLP, computer vision, and shipping models behind APIs.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📖 Table of Contents

- [🔍 Overview](#-overview)
- [🗺️ Curriculum](#️-curriculum)
- [🧠 Deep Learning Modules](#-deep-learning-modules)
- [🛠️ Tech Stack](#️-tech-stack)
- [⚙️ Getting Started](#️-getting-started)
- [📚 Further Reading](#-further-reading)
- [📄 Scope & License](#-scope--license)

## 🔍 Overview

This repository serves as a comprehensive study log and reference for full-stack AI/ML engineering. It covers the entire pipeline:
1. **Data**: Exploratory Data Analysis (EDA) and preprocessing.
2. **Classical ML**: Regression and classification algorithms.
3. **Deep Learning & CV**: Artificial Neural Networks, CNNs, Transfer Learning, and Computer Vision.
4. **NLP**: Natural Language Processing from basics to Transformers.
5. **Deployment**: Serving machine learning models via FastAPI and Flask.

You can clone it, run the notebooks in order, and use it as a reference or a starting point for your own practice.

## 🗺️ Curriculum

The `curriculum/` directory contains an 11-part progressive set of guides and hands-on projects. Each folder has its own detailed README with a full notebook/file breakdown.

**Data & Classical Machine Learning**

| Module | Covers |
|---|---|
| [`01-eda`](curriculum/01-eda/) | Exploratory data analysis and visualization |
| [`02-preprocessing`](curriculum/02-preprocessing/) | Data cleaning, encoding, feature scaling |
| [`03-regression`](curriculum/03-regression/) | Linear, polynomial, SVR, decision tree & random forest regression |
| [`04-classification`](curriculum/04-classification/) | Logistic regression, KNN, SVM, Naive Bayes, decision trees, random forest, k-means |

**Deep Learning & Computer Vision**

| Module | Covers |
|---|---|
| [`05-deep-learning`](curriculum/05-deep-learning/) | ANN projects (e.g., rain prediction) |
| [`06-transfer-learning`](curriculum/06-transfer-learning/) | VGG-16/ResNet/Inception, YOLOv8 object detection |
| [`08-deep-learning-complete-guide`](curriculum/08-deep-learning-complete-guide/) | DL theory + code from fundamentals to transformers, plus deployed demo apps |
| [`11-computer-vision-guide`](curriculum/11-computer-vision-guide/) | OpenCV basics |

**Natural Language Processing**

| Module | Covers |
|---|---|
| [`07-nlp-complete-guide`](curriculum/07-nlp-complete-guide/) | Preprocessing, feature extraction, Word2Vec, classification, POS tagging |

**Deployment & APIs**

| Module | Covers |
|---|---|
| [`09-fastapi-complete-guide`](curriculum/09-fastapi-complete-guide/) | Serving an ML model behind a FastAPI backend |
| [`10-flask-complete-guide`](curriculum/10-flask-complete-guide/) | Flask basics: routes, templates, forms |

## 🧠 Deep Learning Modules

The `deep-learning/` directory focuses specifically on Neural Network fundamentals and practice using Keras and PyTorch. 

| Module | Covers |
|---|---|
| [`practice-notebooks`](deep-learning/practice-notebooks/) | Standalone beginner-to-intermediate tutorial notebooks in Keras and PyTorch |
| [`keras-tf-tutorial`](deep-learning/keras-tf-tutorial/) | A structured TensorFlow 2.0/Keras course covering DL fundamentals through BERT and TF Serving |

## 🛠️ Tech Stack

Key technologies and libraries used across the repository:

| Category | Tools |
|---|---|
| Deep learning frameworks | TensorFlow / Keras, PyTorch (`torch`/`torchvision`) |
| Classical ML | scikit-learn |
| Data handling & Visualization | NumPy, pandas, Matplotlib |
| NLP & CV | NLTK, spaCy, OpenCV |
| Backend & Deployment | FastAPI, Uvicorn, Flask |

## ⚙️ Getting Started

```bash
# 1. Clone the repository
git clone https://github.com/Engrziaullah/full-stack-ai-ml-engineering.git
cd full-stack-ai-ml-engineering

# 2. (Recommended) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Jupyter and open any notebook
jupyter notebook
```

> **Note on Data:** Some modules pull in large third-party datasets (COCO, CIFAR-10, MNIST, Sentiment140) via Git LFS. Run `git lfs pull` after cloning if you need that data, or skip it and just read the code. The COCO dataset's 122k+ label text files are excluded entirely via `.gitignore`.

## 📚 Further Reading

Official documentation and sources for topics studied alongside this repo's own notebooks (Pandas, PyTorch, Matplotlib, Llama 3) are linked in [`resources.md`](resources.md) rather than reproduced here.

## 📄 Scope & License

This is primarily a personal learning archive, but corrections, issue reports, and suggestions are welcome via GitHub Issues or a pull request.

Original notebooks, scripts, and writing are licensed under the [MIT License](LICENSE). The `deep-learning/keras-tf-tutorial/` folder mirrors third-party course material and is included for personal study reference under separate attribution — see [its README](deep-learning/keras-tf-tutorial/README.md).
