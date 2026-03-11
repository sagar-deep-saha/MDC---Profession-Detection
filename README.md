# Face Detection and Profession Classification

A Python application that detects faces in images and videos, then classifies them into different profession/role categories using machine learning.

## Features

- **Face Detection**: Uses OpenCV's Haar Cascade classifiers to detect faces in images and videos
- **Profession Classification**: Classifies detected faces into categories:
  - Engineer
  - Chef
  - Doctor
  - Artist
  - Athlete
  - Other
- **Multiple Input Modes**:
  - Static image analysis
  - Video file processing
  - Live webcam stream
- **Feature Extraction**: Advanced feature extraction including HOG, edge detection, and color distribution
- **Model Training**: Train the classifier with custom face datasets

## Project Structure

```
MDC/
├── src/
│   ├── face_detector.py      # Face detection module
│   ├── classifier.py         # Profession classifier
│   ├── pipeline.py          # Complete analysis pipeline
│   └── train_model.py       # Training script
├── models/                   # Trained models storage
├── data/
│   └── training_images/     # Training data folder
├── main.py                  # Main application entry point
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

1. **Create a virtual environment** (recommended):
```bash
python -m venv venv
venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Usage

### 1. Train the Model

First, prepare your training data in the following structure:

```
data/training_images/
├── Engineer/
│   ├── img1.jpg
│   ├── img2.jpg
│   └── ...
├── Chef/
│   ├── img1.jpg
│   └── ...
├── Doctor/
└── ...
```

Then train:
```bash
python main.py train
```

### 2. Analyze a Single Image

```bash
python main.py image --input path/to/image.jpg --output result.jpg
```

### 3. Process a Video File

```bash
python main.py video --input path/to/video.mp4 --output result.mp4
```

### 4. Live Webcam Analysis

```bash
python main.py webcam --duration 60
```

(Duration in seconds, 0 for continuous. Press 'q' to quit)

## Requirements

- Python 3.7+
- OpenCV (cv2)
- TensorFlow
- NumPy
- scikit-learn
- Pillow

See `requirements.txt` for specific versions.

## How It Works

### Face Detection
The system uses OpenCV's pre-trained Haar Cascade classifiers to detect face regions in images.

### Feature Extraction
For each detected face, the following features are extracted:
- Histogram of Oriented Gradients (HOG) features
- Edge detection features (Canny edges)
- Color channel statistics (mean, std)
- Histogram features

### Classification
A Random Forest classifier is trained on the extracted features and learned categories from your training data.

## Example Output

```
Detected 2 face(s)
  Face 0: Engineer (85.3% confidence)
  Face 1: Chef (72.1% confidence)
```

## Customization

### Add Custom Categories

Edit `src/classifier.py` and modify the `CATEGORIES` list:

```python
CATEGORIES = [
    'Engineer',
    'Chef',
    'Doctor',
    'Artist',
    'Athlete',
    'Your Custom Category',  # Add here
    'Other'
]
```

Then retrain the model with your data.

### Adjust Detection Parameters

In `src/face_detector.py`, modify the `detectMultiScale` parameters:

```python
faces = self.face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,      # How much the image size is reduced
    minNeighbors=4,       # How many neighbors each candidate should have
    minSize=(30, 30)      # Minimum face size
)
```

## Performance Tips

1. **Better Training Data**: Use consistent, high-quality images for training
2. **Balance Categories**: Aim for equal number of images per category
3. **Face Size**: Ensure faces are clearly visible and occupy a good portion of the image
4. **Lighting**: Consistent lighting improves detection accuracy

## Troubleshooting

### No faces detected
- Try adjusting the `scaleFactor` and `minNeighbors` in face detection
- Ensure faces are clear and frontal
- Check image quality and lighting

### Low classification accuracy
- Add more training images
- Ensure balanced distribution across categories
- Use clearer, well-lit images for training

### Webcam not working
- Check camera permissions
- Ensure no other application is using the webcam
- Try a different camera index (modify `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`, etc.)

## License

This project is provided as-is for educational and personal use.

## Future Enhancements

- [ ] Deep learning models (CNN) for better accuracy
- [ ] Emotion detection
- [ ] Age and gender classification
- [ ] Real-time database of classifications
- [ ] Web interface
- [ ] Batch processing
