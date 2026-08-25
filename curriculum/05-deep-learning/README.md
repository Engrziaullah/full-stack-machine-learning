# Deep Learning (Applied ANN Project)

## 🔍 Overview

One applied project: predicting next-day rain from the Australian weather
dataset using an ANN with dropout, batch normalization, and class-weighted
training for the imbalanced target. The generic Keras/PyTorch tutorial
notebooks that used to sit alongside this one were moved to
[deep-learning/practice-notebooks/](../../deep-learning/practice-notebooks/)
to avoid keeping duplicate copies.

## 📚 Notebook

| Notebook | Covers |
|---|---|
| `rain-prediction-ann.ipynb` | Rain prediction ANN (Dense/LSTM/Dropout/BatchNorm, Keras callbacks) trained on `weatherAUS.csv` |

### Note

`archive.zip`, `mnist_train.csv`, and `cnn_model.pth` in this folder are
**not used by `rain-prediction-ann.ipynb`** (which only touches
`weatherAUS.csv`) - they're leftover data from an earlier, different
exercise. Left in place rather than deleted; flag if you'd like them
cleaned up.

## Prerequisites

`numpy`, `pandas`, `seaborn`, `matplotlib`, `scikit-learn`, `tensorflow`/`keras`
