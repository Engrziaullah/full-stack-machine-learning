# 🧠 Deep Learning Module

> A structured collection of deep learning practice notebooks and a comprehensive TensorFlow 2.0/Keras course covering neural networks, computer vision, and NLP.

![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?logo=keras&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)

## 📖 Table of Contents

- [🔍 Overview](#-overview)
- [📓 Practice Notebooks](#-practice-notebooks)
- [🧩 TensorFlow / Keras Course](#-tensorflow--keras-course)
- [⚙️ Getting Started](#️-getting-started)
- [🛠️ Tech Stack & Prerequisites](#️-tech-stack--prerequisites)
- [📄 Scope & Attribution](#-scope--attribution)

## 🔍 Overview

The `deep-learning` folder acts as the core hub for neural network fundamentals and advanced topics within the [Full-Stack AI/ML Engineering](../README.md) repository. It is divided into two primary sections:

1. **Practice Notebooks:** Standalone, beginner-to-intermediate walkthroughs of building, training, and evaluating neural networks using both Keras and PyTorch.
2. **Keras/TF Tutorial:** A structured, topic-by-topic course encompassing everything from basic math and gradient descent to CNNs, RNNs, BERT, and TF Serving.

## 📓 Practice Notebooks

Located in the [`practice-notebooks/`](practice-notebooks/) directory, these notebooks offer self-contained foundational tutorials.

| Notebook | Framework | Covers |
|---|---|---|
| `deep-learning-tutorial-for-beginners.ipynb` | Keras | Dense networks, CNNs, basic tuning, and from-scratch model building. |
| `pytorch-tutorial-for-deep-learning-lovers.ipynb` | PyTorch | Tensors, autograd, custom Datasets, CNNs, and RNNs/LSTMs. |

## 🧩 TensorFlow / Keras Course

Located in the [`keras-tf-tutorial/`](keras-tf-tutorial/) directory, this section mirrors a comprehensive third-party course (see [Attribution](#-scope--attribution)). It is organized into numbered topic folders for progressive learning.

**Foundations & Math**
- `1_digits_recognition` to `9_tensorboard`: Activation functions, derivatives, matrix math, loss functions, gradient descent, neural networks from scratch, and TensorBoard visualization.

**Training Practice & Computer Vision**
- `10_gpu_benchmarking` to `18_transfer_learning`: GPU benchmarking, churn prediction, precision/recall, dropout, imbalanced data handling, CNNs on CIFAR-10, data augmentation, and transfer learning.

**NLP, Sequence Models & MLOps**
- `22_word_embedding` to `49_quantization`: Word embeddings, Word2Vec (Gensim), distributed training, RNN text classification, `tf.data` pipelines, prefetching, BERT introduction and classification, TensorFlow Serving, and model quantization.

*Note: Many folders include an `Exercise/` subfolder with practice problems and solutions.*

## ⚙️ Getting Started

### Recommended Learning Order

1. Start with the **Keras practice notebook** (`practice-notebooks/deep-learning-tutorial-for-beginners.ipynb`) for an initial end-to-end walkthrough.
2. Move to the **PyTorch practice notebook** (`practice-notebooks/pytorch-tutorial-for-deep-learning-lovers.ipynb`) to see how equivalent concepts map to PyTorch.
3. Dive into the **`keras-tf-tutorial/`** folder sequentially to build a deeper, more structured understanding of the math, optimizations, and specialized architectures (CNNs/RNNs/Transformers).

## 🛠️ Tech Stack & Prerequisites

- **Python:** 3.8+
- **Key Libraries:** `tensorflow`, `keras`, `torch`, `torchvision`, `numpy`, `pandas`, `matplotlib`, `scikit-learn`.
- **Hardware:** A GPU is recommended (but not strictly required) for the later topics in the TensorFlow course. The `10_gpu_benchmarking` and `43_distributed_training` sections specifically cover hardware utilization.

*(See the root [`requirements.txt`](../requirements.txt) for the complete list of dependencies.)*

## 📄 Scope & Attribution

- **Original Content:** The notebooks in `practice-notebooks/` are original and licensed under the repository's main [MIT License](../LICENSE).
- **Third-Party Course Material:** The `keras-tf-tutorial/` folder contains companion code for the *Deep Learning using TensorFlow 2.0 and Keras* series by **codebasics (Dhaval Patel)**. This material is included for personal study reference and is **not original work**. All credit for the course design goes to the original author. Please see [`keras-tf-tutorial/README.md`](keras-tf-tutorial/README.md) for full attribution details.
