# NLP Complete Guide

## 🔍 Overview

A structured walkthrough of the classical NLP pipeline: cleaning raw text,
turning it into numeric features, learning word embeddings, classifying
text, and tagging parts of speech. It's the NLP counterpart to
[08-deep-learning-complete-guide/](../08-deep-learning-complete-guide/) in
this repo's "complete guide" series - this folder stays classical
(regex/stemming/TF-IDF/Word2Vec/spaCy), while the deep-learning guide
covers the neural side (RNNs, Transformers, LLMs).

## 📚 Notebooks

| Notebook | Covers |
|---|---|
| `01 Text preprocessing.ipynb` | Cleaning raw text: regex, stopwords, stemming/lemmatization, emoji handling, spelling correction |
| `02 Feature Extraction.ipynb` | Turning text into numeric features: Bag of Words, `CountVectorizer`, TF-IDF |
| `03 Word2vac.ipynb` | Word embeddings via Word2Vec (`gensim`) |
| `04 Text Classification.ipynb` | Text classification plan of attack: Naive Bayes and Random Forest on IMDB reviews |
| `05 POS Tagging.ipynb` | Part-of-speech tagging with spaCy |

## Other files

- `IMDB Review.csv`, `twitter_validation.csv` - datasets used by the notebooks
- `Bag of Words Example.png`, `Summary important NLP feature extraction techniques.png`, `TF-IDF Diagram.png` - concept illustration images referenced inline

## Prerequisites

`nltk`, `spacy`, `gensim`, `scikit-learn`, `textblob`, `ekphrasis`, `pandas`, `numpy`
