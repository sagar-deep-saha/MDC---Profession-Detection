"""
Demo script showing how to use the Face Detection and Classification system
"""

import sys
from pathlib import Path
import numpy as np
import cv2

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from face_detector import FaceDetector
from classifier import ProfessionClassifier

def demo_face_detection():
    """Demo face detection functionality"""
    print("\n=== Face Detection Demo ===")
    
    # Create a simple test image with multiple faces
    # For this demo, we'll use a sample image if available
    
    detector = FaceDetector()
    print("✓ Face detector initialized")
    
    # Example with a test image (if you have one)
    test_image_path = Path(__file__).parent / 'data' / 'test_image.jpg'
    
    if test_image_path.exists():
        print(f"Detecting faces in: {test_image_path}")
        output, faces = detector.detect_faces(str(test_image_path))
        print(f"Detected {len(faces)} face(s)")
    else:
        print("To test face detection:")
        print("1. Place a test image at: data/test_image.jpg")
        print("2. Run this script again")

def demo_classifier_features():
    """Demo feature extraction"""
    print("\n=== Feature Extraction Demo ===")
    
    classifier = ProfessionClassifier()
    
    # Create a dummy face image for demonstration
    dummy_face = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)
    
    print("Extracting features from a sample face image...")
    features = classifier.extract_features(dummy_face)
    
    print(f"✓ Features extracted: {len(features)} features")
    print(f"  Feature vector shape: {features.shape}")
    print(f"  Feature value range: [{features.min():.2f}, {features.max():.2f}]")

def demo_categories():
    """Demo available categories"""
    print("\n=== Available Profession Categories ===")
    
    classifier = ProfessionClassifier()
    
    for idx, category in enumerate(classifier.CATEGORIES, 1):
        print(f"  {idx}. {category}")

def print_usage_instructions():
    """Print usage instructions"""
    print("\n" + "=" * 60)
    print("USAGE INSTRUCTIONS")
    print("=" * 60)
    
    instructions = """
1. PREPARE TRAINING DATA:
   - Create folders in data/training_images/ for each profession:
     * Engineer/
     * Chef/
     * Doctor/
     * Artist/
     * Athlete/
     * Other/
   - Add at least 20 face images per category
   - Images should be clear, well-lit, and show the person's face

2. TRAIN THE MODEL:
   python main.py train
   
3. TEST WITH IMAGES:
   python main.py image --input path/to/image.jpg --output result.jpg
   
4. PROCESS VIDEOS:
   python main.py video --input path/to/video.mp4 --output result.mp4
   
5. USE WEBCAM:
   python main.py webcam --duration 60

PYTHON API USAGE:
   
   from src.pipeline import FaceAnalysisPipeline
   
   pipeline = FaceAnalysisPipeline()
   results = pipeline.analyze_image('test.jpg')
   print(f"Detected {results['faces_detected']} faces")
   for face in results['classifications']:
       print(f"  {face['category']}: {face['confidence']:.1%}")
    """
    
    print(instructions)

def main():
    print("=" * 60)
    print("MDC Face Detection & Classification - Demo")
    print("=" * 60)
    
    demo_categories()
    demo_classifier_features()
    demo_face_detection()
    print_usage_instructions()
    
    print("=" * 60)
    print("For more information, see README.md")
    print("=" * 60)

if __name__ == '__main__':
    main()
