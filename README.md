# AI/ML Learning Notebooks

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Last Updated](https://img.shields.io/badge/last%20updated-2026--08-brightgreen.svg)

A personal collection of notebooks, guides, and small projects built while
learning machine learning and deep learning - from exploratory data analysis
and classical ML through neural networks, NLP, computer vision, and shipping
a model behind an API. Shared publicly for anyone else working through the
same material: clone it, run the notebooks in order, and use it as a
reference or a starting point for your own practice.

## Table of contents

- [How to use this repo](#how-to-use-this-repo)
- [Prerequisites](#prerequisites)
- [Repo structure](#repo-structure)
  - [deep-learning/](#deep-learning)
  - [machine-learning-projects/](#machine-learning-projects)
- [Further reading](#further-reading)
- [Contributing](#contributing)
- [License](#license)

## How to use this repo

```bash
# 1. Clone
git clone https://github.com/Engrziaullah/full-stack-ai-ml-engineering.git
cd full-stack-ai-ml-engineering

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Jupyter and open any notebook
jupyter notebook
```

Some folders pull in large third-party datasets (COCO, CIFAR-10, MNIST,
Sentiment140) via Git LFS - run `git lfs pull` after cloning if you need that
data, or skip it and just read the code if you don't.

## Prerequisites

- Python 3.8+
- Jupyter Notebook or JupyterLab
- [Git LFS](https://git-lfs.com/) if you want the large datasets in
  `machine-learning-projects/06-transfer-learning/` and a few files in
  `07-nlp/` and `05-deep-learning/`
- Key libraries: `numpy`, `pandas`, `matplotlib`, `scikit-learn`,
  `tensorflow`/`keras`, `torch`, `nltk`/`spacy`, `fastapi`, `flask` - see
  [requirements.txt](requirements.txt) for the complete list

## Repo structure

```
.
├── deep-learning/               # Neural networks: Keras, PyTorch, TF course
├── machine-learning-projects/   # 12-part progression: EDA -> CV -> APIs
├── requirements.txt
├── resources.md                 # Links to official docs studied alongside this repo
├── LICENSE
└── .gitattributes                # Git LFS rules for large data files
```

### [deep-learning/](deep-learning/)

Neural network fundamentals and practice, in Keras and PyTorch, plus a
structured TensorFlow 2.0 course (third-party, attributed in its own
README). See [deep-learning/README.md](deep-learning/README.md).

### [machine-learning-projects/](machine-learning-projects/)

A 12-part, roughly progressive set of guides: EDA, preprocessing,
regression, classification, deep learning, transfer learning, NLP (two
passes), a complete deep learning course with deployed demo apps, FastAPI,
Flask, and computer vision. See
[machine-learning-projects/README.md](machine-learning-projects/README.md)
for the full folder map and recommended order.

## Further reading

Official documentation and sources for topics studied alongside this repo's
own notebooks (Pandas, PyTorch, Matplotlib, Llama 3) are linked in
[resources.md](resources.md) rather than reproduced here.

## Contributing

This is primarily a personal learning archive, but corrections, issue
reports, and suggestions are welcome via GitHub Issues or a pull request.

## License

This repository's original notebooks, scripts, and writing are licensed
under the [MIT License](LICENSE). The `deep-learning/keras-tf-tutorial/`
folder mirrors third-party course material and is included for personal
study reference under separate attribution - see
[its README](deep-learning/keras-tf-tutorial/README.md).
