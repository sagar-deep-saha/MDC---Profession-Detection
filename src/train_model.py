"""
Training script for the profession classifier

This script trains the model using sample face images organized in folders
named after the profession categories.
"""

import cv2
import numpy as np
from pathlib import Path
from classifier import ProfessionClassifier
import os

def sanitize_profession_name(name):
    """Remove invalid Windows directory characters"""
    invalid_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    sanitized = name
    for char in invalid_chars:
        sanitized = sanitized.replace(char, '_')
    return sanitized

def train_classifier_from_folder(training_data_path):
    """
    Train classifier from folder structure:
    training_data/
        Engineer/
            img1.jpg
            img2.jpg
        Chef/
            img1.jpg
        ...
    """
    classifier = ProfessionClassifier()
    training_data = Path(training_data_path)
    
    if not training_data.exists():
        print(f"Training data folder not found: {training_data_path}")
        print("Creating sample structure...")
        training_data.mkdir(parents=True, exist_ok=True)
        for category in classifier.CATEGORIES:
            safe_name = sanitize_profession_name(category)
            (training_data / safe_name).mkdir(exist_ok=True)
        print(f"Created folder structure at {training_data_path}")
        return None
    
    all_images = []
    all_labels = []
    
    for idx, category in enumerate(classifier.CATEGORIES):
        safe_name = sanitize_profession_name(category)
        category_path = training_data / safe_name
        
        if not category_path.exists():
            print(f"Warning: Category folder not found: {category_path}")
            continue
        
        image_files = list(category_path.glob('*.jpg')) + list(category_path.glob('*.png'))
        
        if not image_files:
            print(f"No images found in {category_path}")
            continue
        
        print(f"Loading {len(image_files)} images for {category}...")
        
        for img_path in image_files:
            try:
                img = cv2.imread(str(img_path))
                if img is not None:
                    all_images.append(img)
                    all_labels.append(idx)
            except Exception as e:
                print(f"Error loading {img_path}: {e}")
    
    if not all_images:
        print("No training images loaded!")
        return None
    
    print(f"\nTotal images loaded: {len(all_images)}")
    print(f"Label distribution: {np.bincount(all_labels)}")
    
    # Train the classifier
    classifier.train(all_images, all_labels)
    
    # Save the trained model
    model_path = Path(__file__).parent.parent / 'models' / 'profession_classifier.pkl'
    model_path.parent.mkdir(parents=True, exist_ok=True)
    classifier.save_model(str(model_path))
    
    return classifier

if __name__ == "__main__":
    # Training data path
    training_data_path = Path(__file__).parent.parent / 'data' / 'training_images'
    
    print("=== Profession Classifier Training ===")
    print(f"Training data path: {training_data_path}")
    print()
    
    classifier = train_classifier_from_folder(str(training_data_path))
    
    if classifier:
        print("\n✓ Model training complete!")
        print("Model saved to: models/profession_classifier.pkl")
    else:
        print("\nPlease add training images to the data/training_images folder")
        print("and organize them by category (Engineer, Chef, Doctor, etc.)")
