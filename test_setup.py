"""
Test script to verify the Face Detection and Classification project setup
"""

import sys
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError as e:
        print(f"✗ OpenCV import failed: {e}")
        return False
    
    try:
        import numpy
        print("✓ NumPy imported successfully")
    except ImportError as e:
        print(f"✗ NumPy import failed: {e}")
        return False
    
    try:
        import sklearn
        print("✓ scikit-learn imported successfully")
    except ImportError as e:
        print(f"✗ scikit-learn import failed: {e}")
        return False
    
    return True

def test_folder_structure():
    """Test if the project folder structure is correct"""
    print("\nTesting folder structure...")
    
    base_path = Path(__file__).parent
    
    required_folders = [
        'src',
        'data',
        'models',
        '.github'
    ]
    
    required_files = [
        'main.py',
        'README.md',
        'requirements.txt',
        'config.py',
        'src/face_detector.py',
        'src/classifier.py',
        'src/pipeline.py',
        'src/train_model.py',
    ]
    
    all_ok = True
    
    for folder in required_folders:
        folder_path = base_path / folder
        if folder_path.exists() and folder_path.is_dir():
            print(f"✓ {folder}/ exists")
        else:
            print(f"✗ {folder}/ not found")
            all_ok = False
    
    for file in required_files:
        file_path = base_path / file
        if file_path.exists() and file_path.is_file():
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} not found")
            all_ok = False
    
    return all_ok

def test_face_detector():
    """Test if face detection works"""
    print("\nTesting Face Detection module...")
    
    try:
        sys.path.insert(0, str(Path(__file__).parent / 'src'))
        from face_detector import FaceDetector
        
        detector = FaceDetector()
        print("✓ FaceDetector initialized successfully")
        print(f"  Cascade classifier loaded: {not detector.face_cascade.empty()}")
        return True
    except Exception as e:
        print(f"✗ FaceDetector initialization failed: {e}")
        return False

def test_classifier():
    """Test if classifier can be initialized"""
    print("\nTesting Profession Classifier module...")
    
    try:
        sys.path.insert(0, str(Path(__file__).parent / 'src'))
        from classifier import ProfessionClassifier
        
        classifier = ProfessionClassifier()
        print("✓ ProfessionClassifier initialized successfully")
        print(f"  Categories: {classifier.CATEGORIES}")
        print(f"  Number of categories: {len(classifier.CATEGORIES)}")
        return True
    except Exception as e:
        print(f"✗ ProfessionClassifier initialization failed: {e}")
        return False

def main():
    print("=" * 50)
    print("MDC Face Detection Project - Test Suite")
    print("=" * 50)
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Folder Structure", test_folder_structure()))
    results.append(("Face Detector", test_face_detector()))
    results.append(("Classifier", test_classifier()))
    
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    for test_name, passed in results:
        status = "PASSED" if passed else "FAILED"
        print(f"{test_name}: {status}")
    
    all_passed = all(result[1] for result in results)
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✓ All tests passed! Project is ready to use.")
        print("\nNext steps:")
        print("1. Add training images to data/training_images/<category>/")
        print("2. Run: python main.py train")
        print("3. Run: python main.py image --input <image> --output <result>")
    else:
        print("✗ Some tests failed. Please check the errors above.")
    print("=" * 50)
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
