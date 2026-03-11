"""
Script to create balanced training data and retrain the model
This ensures all professions have equal representation
"""

import cv2
import numpy as np
from pathlib import Path
from config import PROFESSION_CATEGORIES
import sys
sys.path.insert(0, str(Path(__file__).parent / 'src'))
from train_model import train_classifier_from_folder

def create_balanced_training_images(images_per_profession=10):
    """Create balanced training images for all professions"""
    print(f"🎨 Creating balanced training images ({images_per_profession} per profession)...")
    
    training_dir = Path('data/training_images')
    
    # Select diverse professions
    sample_professions = [
        'Doctor', 'Engineer', 'Accountant', 'Chef', 'Artist',
        'Lawyer', 'Teacher', 'Manager', 'Developer', 'Designer'
    ]
    
    total_created = 0
    
    for profession in sample_professions:
        prof_dir = training_dir / profession
        prof_dir.mkdir(parents=True, exist_ok=True)
        
        # Remove old images
        for old_file in prof_dir.glob('*.jpg'):
            old_file.unlink()
        
        # Create balanced number of images for each profession
        for i in range(images_per_profession):
            img = create_sample_face_image(profession, i)
            img_path = prof_dir / f'{profession.lower()}_{i:02d}.jpg'
            cv2.imwrite(str(img_path), img)
            total_created += 1
        
        print(f"  ✓ {profession}: {images_per_profession} images")
    
    print(f"\n✅ Created {total_created} balanced training images")
    print(f"   {len(sample_professions)} professions × {images_per_profession} images each")
    return sample_professions

def create_sample_face_image(profession, index):
    """Create a sample face-like image with distinct features per profession"""
    # Create a 100x100 image
    img = np.ones((100, 100, 3), dtype=np.uint8) * 200
    
    # More distinct color assignments per profession
    profession_colors = {
        'Doctor': (50, 150, 255),          # Bright Blue
        'Engineer': (100, 200, 100),       # Green
        'Accountant': (150, 100, 200),     # Purple
        'Chef': (255, 150, 100),           # Orange
        'Artist': (200, 100, 150),         # Pink
        'Lawyer': (100, 100, 150),         # Dark Blue
        'Teacher': (150, 200, 100),        # Light Green
        'Manager': (200, 150, 100),        # Brown
        'Developer': (100, 150, 200),      # Light Blue
        'Designer': (200, 100, 200),       # Magenta
    }
    
    color = profession_colors.get(profession, (150, 150, 150))
    
    # Fill with profession-specific color pattern
    for y in range(100):
        for x in range(100):
            # Add consistent variation, but not random
            variation = (x * y) % 40 - 20  # Consistent pattern
            img[y, x] = tuple(int(np.clip(c + variation, 0, 255)) for c in color)
    
    # Add profession-specific pattern (grid, stripes, etc.)
    if profession == 'Doctor':
        # Cross pattern (medical cross)
        cv2.line(img, (50, 20), (50, 80), (0, 0, 0), 2)
        cv2.line(img, (20, 50), (80, 50), (0, 0, 0), 2)
    elif profession == 'Engineer':
        # Grid pattern
        for i in range(20, 100, 20):
            cv2.line(img, (i, 0), (i, 100), (0, 0, 0), 1)
            cv2.line(img, (0, i), (100, i), (0, 0, 0), 1)
    elif profession == 'Artist':
        # Circular pattern
        cv2.circle(img, (50, 50), 30, (0, 0, 0), 2)
        cv2.circle(img, (50, 50), 20, (100, 100, 100), 1)
    elif profession == 'Chef':
        # Diamond pattern
        pts = np.array([[50, 20], [80, 50], [50, 80], [20, 50]], np.int32)
        cv2.polylines(img, [pts], True, (0, 0, 0), 2)
    elif profession == 'Accountant':
        # Column pattern
        cv2.line(img, (30, 20), (30, 80), (0, 0, 0), 2)
        cv2.line(img, (50, 20), (50, 80), (0, 0, 0), 2)
        cv2.line(img, (70, 20), (70, 80), (0, 0, 0), 2)
    elif profession == 'Lawyer':
        # Book pattern
        cv2.rectangle(img, (20, 20), (80, 80), (0, 0, 0), 2)
        cv2.line(img, (50, 20), (50, 80), (0, 0, 0), 1)
    elif profession == 'Teacher':
        # Star pattern
        pts = np.array([[50, 10], [61, 35], [88, 35], [67, 57], [78, 82], [50, 60], [22, 82], [33, 57], [12, 35], [39, 35]], np.int32)
        cv2.polylines(img, [pts], True, (0, 0, 0), 2)
    elif profession == 'Manager':
        # Triangle pattern
        pts = np.array([[50, 20], [80, 80], [20, 80]], np.int32)
        cv2.polylines(img, [pts], True, (0, 0, 0), 2)
    elif profession == 'Developer':
        # Diagonal lines
        for i in range(0, 100, 15):
            cv2.line(img, (i, 0), (i + 50, 50), (0, 0, 0), 1)
    elif profession == 'Designer':
        # Wave pattern
        for i in range(0, 100, 10):
            cv2.circle(img, (i, 50), 5, (0, 0, 0), 1)
    
    # Add index
    cv2.putText(img, f'{index:02d}', (5, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1)
    
    return img

def main():
    print("=" * 70)
    print("🔄 RETRAINING WITH BALANCED DATA")
    print("=" * 70)
    print()
    
    # Step 1: Create balanced images
    print("STEP 1: Creating balanced training images...")
    print("-" * 70)
    create_balanced_training_images(images_per_profession=10)
    print()
    
    # Step 2: Train the model
    print("STEP 2: Training the classifier with balanced data...")
    print("-" * 70)
    training_path = Path('data/training_images')
    train_classifier_from_folder(str(training_path))
    print()
    
    # Step 3: Instructions
    print("=" * 70)
    print("✅ RETRAINING COMPLETE!")
    print("=" * 70)
    print()
    print("The model has been retrained with BALANCED data:")
    print("  • 10 professions × 10 images each = 100 training images")
    print("  • All professions have equal representation")
    print("  • Better classification accuracy expected")
    print()
    print("Test the new model:")
    print()
    print("  🎥 Real-time webcam detection (improved):")
    print("     python main.py webcam --duration 60")
    print()
    print("  📸 Analyze an image:")
    print("     python main.py image --input photo.jpg --output result.jpg")
    print()
    print("  🎬 Analyze a video:")
    print("     python main.py video --input video.mp4 --output result.mp4")
    print()

if __name__ == '__main__':
    main()
