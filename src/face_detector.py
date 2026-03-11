import cv2
import numpy as np
from pathlib import Path

class FaceDetector:
    """Detects faces in images using OpenCV's Haar Cascade classifier"""
    
    def __init__(self):
        # Load pre-trained cascade classifier
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        if self.face_cascade.empty():
            raise RuntimeError("Failed to load Haar Cascade classifier")
    
    def detect_faces(self, image):
        """
        Detect faces in an image
        
        Args:
            image: numpy array or image path
            
        Returns:
            tuple: (image with rectangles, list of face regions)
        """
        if isinstance(image, str):
            img = cv2.imread(image)
        else:
            img = image.copy()
        
        if img is None:
            raise ValueError("Invalid image provided")
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Detect faces with scaleFactor and minNeighbors for accuracy
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=4,
            minSize=(30, 30)
        )
        
        # Draw rectangles around detected faces
        output_img = img.copy()
        for (x, y, w, h) in faces:
            cv2.rectangle(output_img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        return output_img, faces
    
    def extract_faces(self, image, faces):
        """
        Extract individual face regions
        
        Args:
            image: original image
            faces: list of face coordinates from detect_faces
            
        Returns:
            list: extracted face images
        """
        if isinstance(image, str):
            img = cv2.imread(image)
        else:
            img = image
        
        extracted = []
        for (x, y, w, h) in faces:
            face_region = img[y:y+h, x:x+w]
            extracted.append(face_region)
        
        return extracted
