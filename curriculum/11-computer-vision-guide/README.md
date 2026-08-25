# Computer Vision Guide

## 🔍 Overview

A minimal OpenCV starting point: reading an image and preparing to process
it.

## 📚 Contents

| File | Covers |
|---|---|
| `Day 1.py` | Reading an image with OpenCV (`cv2.imread`) |
| `Brids.jpg` | Sample image used by the script |

### Note

`Day 1.py` currently references a `data/` subfolder that doesn't exist here
(`Brids.jpg` sits at the top level instead) and uses `cv2.imread` where
`cv2.imwrite` was likely intended for the "write image" step - it's an
early, unfinished exercise rather than a working end-to-end script.

## Prerequisites

`opencv-python`
