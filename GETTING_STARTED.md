# Getting Started with MDC Face Detection

## 🎯 Project Summary

This is a **Face Detection and Profession Classification** system that:
- Detects faces in images, videos, and webcam streams
- Classifies each detected face into one of 6 profession categories:
  - **Engineer** - Technical professionals
  - **Chef** - Culinary professionals
  - **Doctor** - Medical professionals
  - **Artist** - Creative professionals
  - **Athlete** - Sports professionals
  - **Other** - Anyone else

## ✅ What's Already Installed

- [x] OpenCV (face detection)
- [x] scikit-learn (machine learning)
- [x] NumPy (numerical computing)
- [x] All source modules ready
- [x] Project folder structure created
- [x] Configuration files ready

## 📁 Project Structure

```
MDC/
├── src/                          # Core modules
│   ├── face_detector.py         # Detects faces using Haar Cascades
│   ├── classifier.py            # Profession classifier model
│   ├── pipeline.py              # Complete analysis pipeline
│   └── train_model.py           # Training script
├── data/
│   └── training_images/         # Your training data goes here
│       ├── Engineer/
│       ├── Chef/
│       ├── Doctor/
│       ├── Artist/
│       ├── Athlete/
│       └── Other/
├── models/                       # Trained models saved here
├── main.py                       # Main application
├── config.py                     # Configuration settings
├── test_setup.py                 # Verification script
├── demo.py                       # Demo and usage guide
├── requirements.txt              # Dependencies
└── README.md                     # Full documentation
```

## 🚀 Quick Start (3 Steps)

### Step 1: Prepare Training Data

Add face images to the training folders. For best results:
- **20+ images per category** (minimum 10)
- **Clear, frontal faces** with visible features
- **Similar lighting and quality** across images
- **JPEG or PNG format**

Example structure:
```
data/training_images/
├── Engineer/
│   ├── engineer1.jpg
│   ├── engineer2.jpg
│   └── ...
├── Chef/
│   ├── chef1.jpg
│   └── ...
└── ...
```

### Step 2: Train the Model

```bash
python main.py train
```

This will:
- Load all images from `data/training_images/`
- Extract features from each face
- Train a Random Forest classifier
- Save the model to `models/profession_classifier.pkl`

Expected output:
```
Loading 25 images for Engineer...
Loading 22 images for Chef...
...
Total images loaded: 142
Classifier trained on 142 samples
✓ Model saved to models/profession_classifier.pkl
```

### Step 3: Use the System

**Analyze a single image:**
```bash
python main.py image --input photo.jpg --output result.jpg
```

**Process a video:**
```bash
python main.py video --input video.mp4 --output result.mp4
```

**Live webcam (30 seconds):**
```bash
python main.py webcam --duration 30
```

## 📊 Example Output

```
Detected 2 face(s)
  Face 0: Engineer (92.5% confidence)
  Face 1: Chef (78.3% confidence)
```

## 🔧 Advanced Usage

### Using the Python API

```python
from src.pipeline import FaceAnalysisPipeline

# Create pipeline
pipeline = FaceAnalysisPipeline()

# Load your trained model
pipeline.classifier.load_model('models/profession_classifier.pkl')

# Analyze image
results = pipeline.analyze_image('photo.jpg')

# Process results
print(f"Detected {results['faces_detected']} faces")
for classification in results['classifications']:
    print(f"  {classification['category']}: {classification['confidence']:.1%}")

# Save output
import cv2
cv2.imwrite('result.jpg', results['image'])
```

### Customizing Categories

Edit `src/classifier.py` and change the `CATEGORIES` list:

```python
CATEGORIES = [
    'Engineer',
    'Chef',
    'Doctor',
    'Artist',
    'Athlete',
    'Your Custom Role',  # Add custom categories
    'Other'
]
```

Then retrain the model with new category images.

### Adjusting Detection Sensitivity

Edit `config.py` and modify `FACE_DETECTION_CONFIG`:

```python
FACE_DETECTION_CONFIG = {
    'scaleFactor': 1.1,      # Higher = faster, lower = more accurate
    'minNeighbors': 4,       # Higher = fewer false positives
    'minSize': (30, 30),     # Minimum face size to detect
}
```

## ⚙️ System Requirements

- **Python 3.7+** (currently using 3.13.3)
- **Webcam** (optional, for live analysis)
- **RAM**: 4GB minimum
- **Storage**: ~500MB for dependencies

## 🐛 Troubleshooting

### No faces detected?
- Ensure faces are **frontal and clearly visible**
- Try lowering `minNeighbors` in config.py
- Check image quality and lighting

### Low classification accuracy?
- Add **more training images** (target 50+ per category)
- Ensure **balanced** distribution across categories
- Use **better quality** training images

### Webcam not working?
- Check webcam permissions
- Ensure no other app is using the webcam
- Try different camera index: modify `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`

## 📚 Documentation

- **README.md** - Full technical documentation
- **config.py** - All configuration options
- **demo.py** - Working examples

## 💡 Tips for Best Results

1. **Quality over Quantity**: Clear, well-lit images > many poor-quality images
2. **Consistent Backgrounds**: Similar backgrounds improve accuracy
3. **Balanced Dataset**: Similar number of images per category
4. **Face Size**: Faces should occupy 20-80% of the image
5. **Diversity**: Include different ages, genders, and ethnicities

## 🎓 How It Works

1. **Face Detection**: Uses OpenCV's Haar Cascade (pre-trained)
2. **Feature Extraction**: Extracts 65+ features (HOG, edges, histograms)
3. **Classification**: Random Forest model predicts the category
4. **Output**: Returns category and confidence score

## 📝 Next Steps

1. ✅ Project is ready
2. 📸 Collect or find face images for each profession
3. 📁 Organize them in `data/training_images/<profession>/`
4. 🏋️ Run `python main.py train`
5. 🧪 Test with your own images/videos
6. 🚀 Deploy or enhance further

## 🤝 Support

Check the README.md for comprehensive documentation, or review the source code in `src/` for implementation details.

Happy face classifying! 🎉
