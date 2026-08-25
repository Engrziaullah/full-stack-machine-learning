# Machine Learning Projects

A numbered, roughly progressive set of guides and hands-on projects, from
exploratory data analysis through classical ML, deep learning, NLP, and
shipping a model behind an API.

## Folder map (suggested order)

| Folder | Topic |
|---|---|
| [01-eda/](01-eda/) | Exploratory data analysis and visualization |
| [02-preprocessing/](02-preprocessing/) | Data cleaning, encoding, scaling |
| [03-regression/](03-regression/) | Linear, polynomial, SVR, decision tree & random forest regression |
| [04-classification/](04-classification/) | Logistic regression, KNN, SVM, Naive Bayes, decision trees, random forest, k-means |
| [05-deep-learning/](05-deep-learning/) | ANN project: rain prediction (see also [deep-learning/](../deep-learning/) for the broader DL curriculum) |
| [06-transfer-learning/](06-transfer-learning/) | VGG-16/ResNet/Inception, YOLOv8 object detection |
| [07-nlp-complete-guide/](07-nlp-complete-guide/) | Structured NLP course: preprocessing, feature extraction, Word2Vec, classification, POS tagging |
| [08-deep-learning-complete-guide/](08-deep-learning-complete-guide/) | Deep learning theory + code from fundamentals through transformers, plus two deployed demo apps |
| [09-fastapi-complete-guide/](09-fastapi-complete-guide/) | Serving an ML model behind a FastAPI backend |
| [10-flask-complete-guide/](10-flask-complete-guide/) | Flask basics: routes, templates, forms |
| [11-computer-vision-guide/](11-computer-vision-guide/) | OpenCV basics |

Every folder above has its own README with a full notebook/file breakdown -
click through for details.

## Notes on specific folders

- **05-deep-learning/**: the two generic tutorial notebooks that used to live
  here were duplicates of the ones in
  [deep-learning/practice-notebooks/](../deep-learning/practice-notebooks/)
  and were removed from here to avoid keeping two copies - only the
  folder-specific `rain-prediction-ann.ipynb` remains.
- **06-transfer-learning/**: includes a downloaded COCO/CIFAR-10 dataset and
  a YOLOv8 weights file. The bulk data is tracked via Git LFS (see
  [.gitattributes](../.gitattributes)) rather than committed as plain files;
  the COCO dataset's 122k+ label text files are excluded entirely via
  `.gitignore` - re-download via the official COCO tools if you need them.
- A previous `07-nlp/` folder (RNN/BERT sentiment experiments) was removed
  as redundant with 07-nlp-complete-guide's more structured coverage; the
  remaining folders were renumbered to close the gap.
- **08-deep-learning-complete-guide/**: has its own detailed
  [README](08-deep-learning-complete-guide/README.md) covering all 40
  notebooks by topic. `Deep learning projects/` contains two small
  Streamlit demo apps (digit recognition, cat vs. dog classifier) with
  their trained model files tracked via Git LFS.

## Prerequisites

- Python 3.8+
- See root [requirements.txt](../requirements.txt) for the full dependency
  list; not every folder needs every package (e.g. only 06, 07, 08 need
  deep learning / NLP libraries - 01 through 04 only need
  `numpy`/`pandas`/`matplotlib`/`scikit-learn`).
- 09-fastapi-complete-guide and 10-flask-complete-guide additionally need
  `fastapi`/`uvicorn` and `flask` respectively.
