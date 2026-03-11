"""
Main script for Face Detection and Profession Classification

This script provides a complete interface for:
1. Training the classifier with custom images
2. Analyzing images for face detection and classification
3. Processing video files
4. Live webcam analysis
"""

import sys
from pathlib import Path
import cv2
import argparse

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from face_detector import FaceDetector
from classifier import ProfessionClassifier
from pipeline import FaceAnalysisPipeline

def main():
    parser = argparse.ArgumentParser(
        description='Face Detection and Profession Classification'
    )
    parser.add_argument(
        'mode',
        choices=['train', 'image', 'video', 'webcam'],
        help='Operation mode'
    )
    parser.add_argument(
        '--input',
        type=str,
        help='Input file path (for image/video modes)'
    )
    parser.add_argument(
        '--output',
        type=str,
        help='Output file path (for image/video modes)'
    )
    parser.add_argument(
        '--duration',
        type=int,
        default=30,
        help='Duration for webcam mode (seconds, 0 for continuous)'
    )
    parser.add_argument(
        '--model',
        type=str,
        default='models/profession_classifier.pkl',
        help='Path to trained model'
    )
    
    args = parser.parse_args()
    
    # Initialize pipeline
    pipeline = FaceAnalysisPipeline()
    
    # Load model if it exists
    model_path = Path(__file__).parent / args.model
    if model_path.exists():
        try:
            pipeline.classifier.load_model(str(model_path))
            print(f"✓ Model loaded: {model_path}")
        except Exception as e:
            print(f"Warning: Could not load model: {e}")
            print("Using untrained classifier")
    else:
        print(f"Warning: Model not found at {model_path}")
        print("Please train the model first using: python main.py train")
    
    # Execute selected mode
    if args.mode == 'train':
        print("\n=== Training Mode ===")
        from src.train_model import train_classifier_from_folder
        training_path = Path(__file__).parent / 'data' / 'training_images'
        train_classifier_from_folder(str(training_path))
    
    elif args.mode == 'image':
        if not args.input:
            print("Error: --input required for image mode")
            return
        
        input_path = Path(args.input)
        if not input_path.exists():
            print(f"Error: Input file not found: {args.input}")
            return
        
        print(f"\n=== Analyzing Image: {args.input} ===")
        
        results = pipeline.analyze_image(str(input_path))
        
        print(f"\nDetected {results['faces_detected']} face(s)")
        for classification in results['classifications']:
            print(f"  Face {classification['id']}: {classification['category']} "
                  f"({classification['confidence']:.1%} confidence)")
        
        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            cv2.imwrite(str(output_path), results['image'])
            print(f"\n✓ Output saved: {args.output}")
        else:
            cv2.imshow('Face Classification Results', results['image'])
            print("\nPress any key to close the window...")
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    
    elif args.mode == 'video':
        if not args.input:
            print("Error: --input required for video mode")
            return
        
        input_path = Path(args.input)
        if not input_path.exists():
            print(f"Error: Input file not found: {args.input}")
            return
        
        print(f"\n=== Processing Video: {args.input} ===")
        
        output_path = args.output if args.output else None
        pipeline.analyze_video(str(input_path), output_path)
        
        if output_path:
            print(f"✓ Output saved: {output_path}")
    
    elif args.mode == 'webcam':
        print(f"\n=== Webcam Mode (Duration: {args.duration}s) ===")
        pipeline.analyze_webcam(args.duration)
    
    print("\nDone!")

if __name__ == '__main__':
    main()
