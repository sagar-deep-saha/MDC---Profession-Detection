# MDC - Face Detection and Classification Project

## Project Overview
A Python machine learning project for detecting and classifying faces into different profession/role categories (Engineer, Chef, Doctor, Artist, Athlete, Other).

## Tech Stack
- **Language**: Python 3.7+
- **Core Libraries**: OpenCV, TensorFlow, scikit-learn, NumPy
- **ML Approach**: Feature extraction + Random Forest classification
- **Face Detection**: OpenCV Haar Cascades
- **Input Modes**: Images, videos, webcam streams

## Key Modules
1. `face_detector.py` - Haar Cascade face detection
2. `classifier.py` - Profession classification model
3. `pipeline.py` - Complete analysis pipeline
4. `train_model.py` - Model training from labeled images
5. `main.py` - CLI interface

## Setup Status
- [x] Project scaffolding complete
- [x] Core modules implemented
- [x] Training pipeline created
- [x] Documentation provided

## Next Steps
1. Create training data folder structure in `data/training_images/`
2. Collect labeled face images for each category
3. Run `python main.py train` to train the classifier
4. Use analysis modes: image, video, or webcam

## Usage Commands
- Train: `python main.py train`
- Image: `python main.py image --input img.jpg --output result.jpg`
- Video: `python main.py video --input video.mp4 --output result.mp4`
- Webcam: `python main.py webcam --duration 60`
