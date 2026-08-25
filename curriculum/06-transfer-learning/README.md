# Transfer Learning & Object Detection

## 🔍 Overview

Transfer learning with pretrained CNN backbones in PyTorch, plus a YOLOv8
object-detection setup for comparison with the classification-focused
notebooks elsewhere in this repo.

## 📚 Notebook

| Notebook | Covers |
|---|---|
| `VGG-16, Resnet and Inception etc models.ipynb` | Transfer learning in PyTorch across VGG-16, ResNet, Inception, and DenseNet-121; also touches `ultralytics` YOLOv8 |

## Data

- `yolov8s.pt` - pretrained YOLOv8 weights (tracked via Git LFS)
- `data/` - CIFAR-10 (Git LFS) and a small MNIST-style sample
- `datasets/` - COCO 2017 metadata/annotations; the 122k+ per-image label
  files are excluded via `.gitignore` (re-download via the official COCO
  tools if you need them - see the root README)
- `runs/` - a near-empty YOLO training run directory left over from a local run

## Prerequisites

`torch`, `torchvision`, `ultralytics`, `matplotlib`, `numpy`
