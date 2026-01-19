# OpenCV Webcam Processing Exercise

This project is a Python exercise using **OpenCV** to access a webcam, stream real-time video, and apply basic image processing transformations.

The program allows switching between different visual modes using keyboard controls.

---

## Objectives

- Install and use the OpenCV library
- Access the computer webcam
- Stream real-time video
- Apply basic image transformations:
  - Grayscale
  - Blur
  - Edge detection
- Display multiple processed views simultaneously

---

## Technologies Used

- Python 3
- OpenCV (`cv2`)
- NumPy
- Visual Studio Code

---

## Features

- Real-time webcam capture
- Multiple visualization modes:
  - Original image
  - Grayscale
  - Gaussian blur
  - Edge detection (Canny)
  - All views displayed together
- Keyboard-controlled mode switching

---

## Controls

| Key | Mode |
|----|-----|
| `0` | Original video |
| `1` | Grayscale |
| `2` | Blur |
| `3` | Edges |
| `4` | All views (stacked) |
| `q` or `ESC` | Quit program |

---

## How It Works

1. The webcam is accessed using `cv2.VideoCapture`
2. Each frame is processed in real time
3. Image transformations are applied using OpenCV functions:
   - `cv2.cvtColor()` for grayscale
   - `cv2.GaussianBlur()` for blur
   - `cv2.Canny()` for edge detection
4. A custom function stacks multiple image outputs into a single window
5. Keyboard input changes the visualization mode

---

## Installation

Install OpenCV using pip:

```bash
pip install opencv-python

