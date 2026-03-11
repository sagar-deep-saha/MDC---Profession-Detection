"""
Quick setup script to create sample training data and train the model
This helps get you started with the system
"""

import cv2
import numpy as np
from pathlib import Path
from config import PROFESSION_CATEGORIES
import sys
sys.path.insert(0, str(Path(__file__).parent / 'src'))
from train_model import train_classifier_from_folder

def create_sample_training_images():
    """Create sample training images for testing"""
    print("🎨 Creating sample training images...")
    
    training_dir = Path('data/training_images')
    
    # Create sample images for a few professions
    sample_professions = ['Doctor', 'Engineer', 'Accountant', 'Chef', 'Artist']
    
    for profession in sample_professions:
        prof_dir = training_dir / profession
        prof_dir.mkdir(parents=True, exist_ok=True)
        
        # Create 5 sample images for each profession
        for i in range(5):
            # Create a random face-like image (for testing)
            img = create_sample_face_image(profession, i)
            img_path = prof_dir / f'{profession.lower()}_{i}.jpg'
            cv2.imwrite(str(img_path), img)
            print(f"  ✓ Created {img_path}")
    
    print(f"\n✅ Created sample images in {training_dir}")
    return sample_professions

def create_sample_face_image(profession, index):
    """Create a sample face-like image for testing"""
    # Create a 100x100 image
    img = np.ones((100, 100, 3), dtype=np.uint8) * 200
    
    # Add some variation based on profession (different colors/patterns)
    profession_colors = {
        'Doctor': (50, 150, 255),      # Blue-ish
        'Engineer': (100, 200, 100),   # Green-ish
        'Accountant': (150, 100, 200), # Purple-ish
        'Chef': (100, 150, 200),       # Light blue
        'Artist': (200, 100, 150),     # Pink-ish
    }
    
    color = profession_colors.get(profession, (150, 150, 150))
    
    # Add color variation
    for y in range(100):
        for x in range(100):
            img[y, x] = tuple(int(np.clip(c + np.random.randint(-20, 20), 0, 255)) for c in color)
    
    # Add some features (circles and lines to simulate facial features)
    cv2.circle(img, (30, 30), 8, (100, 100, 100), -1)  # Left eye
    cv2.circle(img, (70, 30), 8, (100, 100, 100), -1)  # Right eye
    cv2.circle(img, (50, 50), 5, (0, 0, 0), -1)        # Nose
    cv2.line(img, (30, 70), (70, 70), (150, 100, 100), 2)  # Mouth
    
    # Add index variation
    cv2.putText(img, str(index), (5, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0, 0, 0), 1)
    
    return img

def main():
    print("=" * 70)
    print("🚀 QUICK START - Training Setup")
    print("=" * 70)
    print()
    
    # Step 1: Create sample images
    print("STEP 1: Creating sample training images...")
    print("-" * 70)
    create_sample_training_images()
    print()
    
    # Step 2: Train the model
    print("STEP 2: Training the classifier...")
    print("-" * 70)
    training_path = Path('data/training_images')
    train_classifier_from_folder(str(training_path))
    print()
    
    # Step 3: Instructions
    print("=" * 70)
    print("✅ SETUP COMPLETE!")
    print("=" * 70)
    print()
    print("You can now use these commands:")
    print()
    print("  🎥 Real-time webcam detection:")
    print("     python main.py webcam --duration 60")
    print()
    print("  📸 Analyze an image:")
    print("     python main.py image --input photo.jpg --output result.jpg")
    print()
    print("  🎬 Analyze a video:")
    print("     python main.py video --input video.mp4 --output result.mp4")
    print()
    print("📝 NOTE: For better accuracy, add real face images to:")
    print("   data/training_images/<profession>/")
    print()
    print("Then retrain:")
    print("   python main.py train")
    print()

if __name__ == '__main__':
    main()
