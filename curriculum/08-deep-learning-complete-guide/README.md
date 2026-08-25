# Deep Learning Complete Guide

## 🔍 Overview

This folder is a study log built while working through deep learning end to
end: perceptrons and the math behind training, ANNs (with three applied
projects), regularization and optimization, CNNs and transfer learning
(including an applied age/gender prediction project), RNNs/LSTMs/GRUs, and
finally attention, Transformers, and LLMs. It's a learning collection rather
than a packaged library - expect notebook-style code (exploratory cells,
inline notes, some repetition) rather than a production module.

It's the deep-learning counterpart to
[07-nlp-complete-guide/](../07-nlp-complete-guide/), this repo's other
"complete guide" folder.

Two small deployed demo apps (digit recognition, cat vs. dog classifier)
live alongside the notebooks in
[Deep learning projects/](Deep%20learning%20projects/) - see below.

## 📚 Notebooks

All notebooks live in
[`Deep Learning theory and code full course Zero to pro/`](Deep%20Learning%20theory%20and%20code%20full%20course%20Zero%20to%20pro/).
40 files total: 38 real topic notebooks, 1 environment sanity-check script,
and 1 currently-empty file (see notes below).

### Foundations

| Notebook | Covers |
|---|---|
| `01-introduction-of-deep-learning.ipynb` | What deep learning is |
| `02-types-of-neural-networks.ipynb` | Network architectures overview |
| `03-history-of-deep-learning.ipynb` | Field history |
| `04 ANN Overview .ipynb` | ⚠️ Currently empty (0 bytes) - see note below |
| `04-neuron-vs-perceptron.ipynb` | Biological neuron vs. perceptron |
| `05-hinge-loss-perceptron.ipynb` | Hinge loss for perceptrons |
| `09-loss-functions-in-ml-dl.ipynb` | Loss functions in ML/DL |
| `10-memoization-ipynb.ipynb` | Memoization |
| `11-gradient-descent-in-neural-networks.ipynb` | Gradient descent |

### ANNs: training and optimization

| Notebook | Covers |
|---|---|
| `06-customer-churn-prediction-using-ann-pynb.ipynb` | Applied ANN project: customer churn prediction |
| `07-handwritten-digit-classification-using-ann.ipynb` | MNIST with a plain ANN |
| `08-graduate-admission-prediction-ann.ipynb` | Applied ANN project: graduate admission prediction |
| `12-how-improve-neural-network-performance.ipynb` | Performance improvement techniques |
| `13-feature-scaling.ipynb` | Feature scaling |
| `14-dropout-in-neural-networks.ipynb` | Dropout regularization |
| `15-dropout-regression-example.ipynb` | Dropout applied to regression |
| `17-batch-normalization.ipynb` | Batch normalization |
| `18-optimizers.ipynb` | Optimizer comparison |
| `19-keras-tuner-hyperparameter.ipynb` | Hyperparameter tuning with Keras Tuner |

### CNNs and transfer learning

| Notebook | Covers |
|---|---|
| `20-what-convolutional-neural-network-cnn.ipynb` | CNN fundamentals |
| `21-history-of-cnn.ipynb` | CNN history |
| `22-padding-strides-and-pooling-layers-in-cnn.ipynb` | Padding, strides, pooling |
| `23-cnn-architecture.ipynb` | CNN architecture |
| `24-what-is-transfer-learning.ipynb` | Transfer learning concepts |
| `25-transfer-learning-feature-extraction.ipynb` | Feature extraction |
| `26 transfer_learning_finetuning.ipynb` | Fine-tuning |
| `27 transfer_learning_feature_extraction(with data_augmentation).ipynb` | Feature extraction + data augmentation |
| `28 transfer_learning_feature_extraction(without_data_augmentation).ipynb` | Feature extraction, no augmentation |
| `29-keras-functional-api-functional-model.ipynb` | Keras Functional API |
| `functional_api_demo.ipynb` | Functional API demo |
| `age_gender_revised.ipynb` | Applied project: age/gender prediction on the UTKFace dataset via transfer learning |

### Sequence models

| Notebook | Covers |
|---|---|
| `30 What is an RNN (Recurrent Neural Network) .ipynb` | RNN fundamentals |
| `31 LSTM (Long Short-Term Memory).ipynb` | LSTM |
| `32 GRU (Gated Recurrent Unit) Complete Guide.ipynb` | GRU |
| `33 Deep RNN (Deep Recurrent Neural Network) - Complete Guide.ipynb` | Deep RNN |
| `34 Bidirectional RNN.ipynb` | Bidirectional RNN |

### Transformers and LLMs

| Notebook | Covers |
|---|---|
| `35 LLM (Large Language Model) Complete Guide.ipynb` | LLM fundamentals |
| `36 encoder_decoder_attention.ipynb` | Encoder-decoder attention |
| `37 Transformer guide.ipynb` | Transformer architecture |

### Notes

- **`04 ANN Overview .ipynb` is empty (0 bytes)** and has been since before
  this repo was reorganized - the original content (which should have
  covered ANN architecture, forward propagation, activation functions, and
  a hand-traced forward pass) wasn't recoverable from the source material.
  Left in place rather than silently deleted; `04-neuron-vs-perceptron.ipynb`
  covers related ground in the meantime. If you have a working copy, it'd
  be a welcome addition.
- **`checking.ipynb`** isn't a topic notebook - it's a short environment
  sanity check (confirms TensorFlow/PyTorch import correctly) left over
  from setup. Not part of the curriculum above.
- Numbering has a couple of gaps (no `16`) and `04` is used twice
  (`04 ANN Overview .ipynb` and `04-neuron-vs-perceptron.ipynb`); notebooks
  were added over time and the sequence isn't perfectly continuous.

## Deep learning projects/

Two small Streamlit demo apps, each shipped with a trained model:

| Project | What it does |
|---|---|
| [Handwritten Digit Recognition/](Deep%20learning%20projects/Handwritten%20Digit%20Recognition/) | Draws/classifies handwritten digits via a trained model (`model.h5`, tracked with Git LFS) |
| [cat vs dog classifier/](Deep%20learning%20projects/cat%20vs%20dog%20classifier/) | Classifies cat vs. dog images via a trained model (`cat_dog_model.h5`, tracked with Git LFS) |

## Prerequisites

- Python 3.8+
- `tensorflow`/`keras`, `torch`, `numpy`, `pandas`, `matplotlib`, `scikit-learn`
- `streamlit` if you want to run the two demo apps
- See root [requirements.txt](../../requirements.txt) for the full list
