import cv2
import numpy as np
from face_detector import FaceDetector
from classifier import ProfessionClassifier
from pathlib import Path

class FaceAnalysisPipeline:
    """Complete pipeline for face detection and classification"""
    
    def __init__(self):
        self.detector = FaceDetector()
        self.classifier = ProfessionClassifier()
    
    def analyze_image(self, image_path):
        """
        Analyze an image and classify detected faces
        
        Args:
            image_path: path to image file
            
        Returns:
            dict: results with image and classifications
        """
        # Read image
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        # Detect faces
        output_img, faces = self.detector.detect_faces(img)
        
        results = {
            'image': output_img,
            'faces_detected': len(faces),
            'classifications': []
        }
        
        if len(faces) == 0:
            print("No faces detected in image")
            return results
        
        # Extract and classify each face
        extracted_faces = self.detector.extract_faces(img, faces)
        
        for i, (face_img, (x, y, w, h)) in enumerate(zip(extracted_faces, faces)):
            category, confidence = self.classifier.predict(face_img)
            
            results['classifications'].append({
                'id': i,
                'category': category,
                'confidence': round(confidence, 3),
                'location': {'x': x, 'y': y, 'width': w, 'height': h}
            })
            
            # Add text to image
            text = f"{category} ({confidence:.2%})"
            cv2.putText(output_img, text, (x, y - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        results['image'] = output_img
        return results
    
    def analyze_video(self, video_path, output_path=None):
        """
        Analyze video stream and classify faces
        
        Args:
            video_path: path to video file
            output_path: optional path to save output video
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise ValueError(f"Cannot open video: {video_path}")
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        out = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # Detect faces
            output_frame, faces = self.detector.detect_faces(frame)
            
            if len(faces) > 0:
                extracted_faces = self.detector.extract_faces(frame, faces)
                
                for face_img, (x, y, w, h) in zip(extracted_faces, faces):
                    category, confidence = self.classifier.predict(face_img)
                    text = f"{category} ({confidence:.2%})"
                    cv2.putText(output_frame, text, (x, y - 10),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            
            if out:
                out.write(output_frame)
            
            # Display frame
            cv2.imshow('Face Classification', output_frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        if out:
            out.release()
        cv2.destroyAllWindows()
        
        print(f"Processed {frame_count} frames")
    
    def analyze_webcam(self, duration_seconds=30):
        """
        Analyze live webcam feed
        
        Args:
            duration_seconds: how long to run (0 for continuous)
        """
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            raise RuntimeError("Cannot open webcam")
        
        import time
        start_time = time.time()
        
        print("Webcam analysis started. Press 'q' to quit.")
        print(f"Running for {duration_seconds} seconds...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Detect faces
            output_frame, faces = self.detector.detect_faces(frame)
            
            if len(faces) > 0:
                extracted_faces = self.detector.extract_faces(frame, faces)
                
                for face_img, (x, y, w, h) in zip(extracted_faces, faces):
                    category, confidence = self.classifier.predict(face_img)
                    text = f"{category} ({confidence:.2%})"
                    cv2.putText(output_frame, text, (x, y - 10),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            
            cv2.imshow('Face Classification', output_frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
            
            if duration_seconds > 0:
                elapsed = time.time() - start_time
                if elapsed >= duration_seconds:
                    break
        
        cap.release()
        cv2.destroyAllWindows()
