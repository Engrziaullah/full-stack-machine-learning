# Deep Learning

Two kinds of content live here:

- **[practice-notebooks/](practice-notebooks/)** - standalone deep learning
  tutorial notebooks (Keras and PyTorch), covering a self-contained
  beginner-to-intermediate walkthrough of building, training, and evaluating
  neural networks.
- **[keras-tf-tutorial/](keras-tf-tutorial/)** - a third-party TensorFlow
  2.0/Keras course followed for study (see its README for full attribution),
  covering neural network fundamentals through BERT, TF Serving, and
  quantization.

## Recommended order

1. Start with `practice-notebooks/deep-learning-tutorial-for-beginners.ipynb`
   for a from-scratch Keras walkthrough (dense networks, CNNs, basic tuning).
2. Then `practice-notebooks/pytorch-tutorial-for-deep-learning-lovers.ipynb`
   to see the same ideas in PyTorch (tensors, autograd, custom `Dataset`s,
   CNNs, RNNs/LSTMs).
3. Move to `keras-tf-tutorial/` for a more structured, topic-by-topic course
   (see its own README for the suggested order within that folder).

## Prerequisites

- Python 3.8+
- `numpy`, `pandas`, `matplotlib`, `scikit-learn`
- `tensorflow`/`keras` and `torch`/`torchvision` (see root
  [requirements.txt](../requirements.txt))
- Basic Python and a first pass at classical ML (see
  [machine-learning-projects/](../machine-learning-projects/) if you want
  that grounding first)
