# Keras / TensorFlow 2.0 Tutorial (Third-Party Source)

> **Attribution:** the notebooks in this folder are companion code for the
> [Deep Learning using TensorFlow 2.0 and Keras](https://www.youtube.com/playlist?list=PLeo1K3hjS3uu7CxAacxVndI4bE_o3BDtO)
> YouTube playlist by **codebasics (Dhaval Patel)**. They are **not my
> original work** - I worked through the series and kept the notebooks
> (including my own exercise solutions where present) here as a personal
> study reference. All credit for the course design and base code goes to
> the original author. If you want the canonical, up-to-date version, go to
> the source playlist and the [codebasics GitHub](https://github.com/codebasics).

Original description from the source repo:

> Learn deep learning with tensorflow2.0, keras and python through this
> comprehensive deep learning tutorial series. Learn deep learning from
> scratch. Deep learning series for beginners. Tensorflow tutorials,
> tensorflow 2.0 tutorial. deep learning tutorial python.

## What's here

Numbered topic folders (`1_digits_recognition` through `49_quantization`)
covering, roughly in order:

1. Neural network basics - digits/fashion MNIST, activation functions,
   derivatives, matrix math, loss functions, gradient descent, backprop from
   scratch, SGD vs. GD, TensorBoard
2. Training practice - GPU benchmarking, churn prediction, precision/recall,
   dropout, imbalanced data, CNNs on CIFAR-10, data augmentation, transfer
   learning
3. NLP/sequence topics - word embeddings, Word2Vec, distributed training,
   RNN text classification, tf.data pipelines, prefetching, BERT, TF Serving,
   quantization

Many folders include an `Exercise/` subfolder with practice problems and,
where solved, an accompanying `*_exercise_solution.ipynb`.

## Suggested order

Go through the numbered folders in order the first time - later topics (BERT,
quantization, TF Serving) assume the earlier neural-network fundamentals.

## Prerequisites

- Python 3.8+
- `tensorflow`, `keras` (see root [requirements.txt](../../requirements.txt))
- A GPU is recommended but not required for the earlier folders; the
  `10_gpu_benchmarking` and `43_distributed_training` folders specifically
  compare CPU/GPU performance.
