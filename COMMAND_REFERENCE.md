# 🚀 Quick Command Reference

## Available Commands

Your Face Detection & Profession Classification system supports 4 main modes:

---

## 1️⃣ TRAIN Mode
**Train the classifier with your collected images**

```bash
python main.py train
```

### What it does:
- Loads all images from `data/training_images/<profession>/`
- Extracts facial features from each image
- Trains a Random Forest classifier
- Saves the trained model to `models/profession_classifier.pkl`

### Requirements:
- Images organized in profession folders: `data/training_images/Doctor/`, etc.
- Minimum: 10-20 images per profession
- Recommended: 50+ images per profession

### Example:
```bash
python main.py train
```

Output:
```
=== Training Mode ===
Loading 5 images for Doctor...
Loading 8 images for Engineer...
...
Total images loaded: 150
Model saved to models/profession_classifier.pkl
```

---

## 2️⃣ IMAGE Mode
**Detect and classify faces in a single image**

```bash
python main.py image --input <image_file> [--output <output_file>]
```

### Parameters:
- `--input` (required): Path to input image (JPG, PNG, etc.)
- `--output` (optional): Path to save annotated image

### Examples:

**Analyze and display results:**
```bash
python main.py image --input photo.jpg
```

**Analyze and save result:**
```bash
python main.py image --input photo.jpg --output result.jpg
```

**With custom model:**
```bash
python main.py image --input photo.jpg --output result.jpg --model models/my_model.pkl
```

### Output:
- Console: Face count and classifications
- Image: Boxes around faces with profession labels and confidence scores

Example output:
```
=== Analyzing Image: photo.jpg ===

Detected 2 face(s)
  Face 1: Doctor (87% confidence)
  Face 2: Engineer (92% confidence)

✓ Result saved to result.jpg
```

---

## 3️⃣ VIDEO Mode
**Detect and classify faces in video files**

```bash
python main.py video --input <video_file> --output <output_file> [--display True]
```

### Parameters:
- `--input` (required): Path to input video file
- `--output` (required): Path to save annotated video
- `--display` (optional): Show live preview during processing

### Examples:

**Process video and save result:**
```bash
python main.py video --input input.mp4 --output output.mp4
```

**Process with live preview:**
```bash
python main.py video --input meeting.mp4 --output result.mp4 --display True
```

**Different formats:**
```bash
python main.py video --input video.avi --output result.avi
python main.py video --input video.mov --output result.mov
```

### Output:
- Video file: Same format as input with annotations
- Each detected face has a box with profession label
- Confidence scores displayed

---

## 4️⃣ WEBCAM Mode
**Real-time detection from webcam**

```bash
python main.py webcam [--duration <seconds>] [--display True]
```

### Parameters:
- `--duration` (optional): How long to run in seconds (0 = continuous, default=30)
- `--display` (optional): Show live video (default=True)
- `--model` (optional): Path to custom model

### Examples:

**Run for 60 seconds:**
```bash
python main.py webcam --duration 60
```

**Run continuously:**
```bash
python main.py webcam --duration 0
```

**Run with custom model:**
```bash
python main.py webcam --duration 120 --model models/my_model.pkl
```

**Start with display off:**
```bash
python main.py webcam --duration 30 --display False
```

### Output:
- Live video with face detection boxes
- Real-time profession classification
- Confidence scores for each face
- Press 'Q' to quit early

---

## 📋 Complete Examples

### Example 1: Train, then test
```bash
# Step 1: Train with your images
python main.py train

# Step 2: Test with an image
python main.py image --input test_photo.jpg --output result.jpg

# Step 3: Test with video
python main.py video --input test_video.mp4 --output output.mp4

# Step 4: Real-time detection
python main.py webcam --duration 60
```

### Example 2: Batch process images
```bash
# Train once
python main.py train

# Then analyze multiple images
python main.py image --input photo1.jpg --output result1.jpg
python main.py image --input photo2.jpg --output result2.jpg
python main.py image --input photo3.jpg --output result3.jpg
```

### Example 3: Video meeting analysis
```bash
# Analyze a meeting recording
python main.py video --input meeting_recording.mp4 --output meeting_analysis.mp4 --display True
```

### Example 4: Live monitoring
```bash
# Monitor professions in real-time for 5 minutes
python main.py webcam --duration 300 --display True
```

---

## 🎯 Common Use Cases

### Use Case 1: Photo Gallery Analysis
```bash
# You have 100 photos to analyze
python main.py train  # First time: train your model

# Then create a batch script to process all:
for /l %i in (1,1,100) do (
    python main.py image --input photo_%i.jpg --output result_%i.jpg
)
```

### Use Case 2: Event Recording Analysis
```bash
# Analyze an event recording
python main.py video --input event.mp4 --output event_analyzed.mp4
```

### Use Case 3: Security Monitoring
```bash
# Monitor security camera feed
python main.py webcam --duration 0  # Run continuously
```

### Use Case 4: Testing & Development
```bash
# Quick test with your webcam
python main.py webcam --duration 10
```

---

## ⚙️ Advanced Options

### Custom Model Path
```bash
python main.py image --input photo.jpg --output result.jpg --model models/custom_model.pkl
```

### Different Video Formats
```bash
# MP4
python main.py video --input video.mp4 --output output.mp4

# AVI
python main.py video --input video.avi --output output.avi

# MOV
python main.py video --input video.mov --output output.mov

# FLV
python main.py video --input video.flv --output output.flv
```

---

## ❌ Troubleshooting Commands

### Problem: No faces detected
```bash
# Check configuration in config.py and try with different settings
# Then test again
python main.py image --input photo.jpg
```

### Problem: Model not found
```bash
# Train the model first
python main.py train

# Then use it
python main.py image --input photo.jpg --output result.jpg
```

### Problem: Low accuracy
```bash
# You need more training images. Add more images to:
# data/training_images/<profession>/

# Then retrain
python main.py train
```

---

## 📊 Understanding Output

### Console Output Example (Image Mode):
```
=== Analyzing Image: photo.jpg ===

Detected 3 face(s)
  Face 1: Doctor (87% confidence)
  Face 2: Engineer (92% confidence)
  Face 3: Accountant (78% confidence)

✓ Result saved to result.jpg
```

### What the numbers mean:
- **87% confidence**: Model is 87% confident this is a Doctor
- Higher confidence = more reliable prediction
- Minimum confidence threshold: 30% (can be changed in config.py)

---

## 🎓 Learning Path

1. **First Time Setup:**
   ```bash
   python setup_professions.py  # Already done
   ```

2. **Collect Training Data:**
   - Add images to `data/training_images/<profession>/`

3. **Train Model:**
   ```bash
   python main.py train
   ```

4. **Test with Image:**
   ```bash
   python main.py image --input test.jpg --output result.jpg
   ```

5. **Test with Video:**
   ```bash
   python main.py video --input test.mp4 --output result.mp4
   ```

6. **Live Testing:**
   ```bash
   python main.py webcam --duration 60
   ```

---

## 📞 Quick Reference Card

```
┌─────────────────────────────────────────────────┐
│         COMMAND QUICK REFERENCE                  │
├─────────────────────────────────────────────────┤
│ python main.py train                            │
│   → Train model with images in data/            │
│                                                 │
│ python main.py image --input X.jpg              │
│   → Detect faces in image                       │
│                                                 │
│ python main.py image --input X.jpg --output Y.jpg
│   → Detect and save annotated image             │
│                                                 │
│ python main.py video --input X.mp4 --output Y.mp4
│   → Detect in video and save result             │
│                                                 │
│ python main.py webcam --duration 60             │
│   → Real-time detection for 60 seconds          │
│                                                 │
│ python main.py --help                           │
│   → Show all available options                  │
└─────────────────────────────────────────────────┘
```

---

## 🎉 You're Ready!

Now you know how to use all the commands. Pick one and get started:

```bash
# Option 1: Train first
python main.py train

# Option 2: Test with an image
python main.py image --input photo.jpg

# Option 3: Test with webcam
python main.py webcam --duration 30
```

For more details, see:
- `DOCUMENTATION_INDEX.md` - Full navigation guide
- `PROJECT_STATUS.md` - Complete project overview
- `PROFESSIONS_GUIDE.md` - Detailed system guide

---

**Happy Face Detection! 👤👤👤**
