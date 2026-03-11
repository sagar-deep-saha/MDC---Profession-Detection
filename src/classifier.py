import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import cv2
from pathlib import Path
import pickle
import sys
from pathlib import Path

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config import PROFESSION_CATEGORIES

class ProfessionClassifier:
    """Classifies detected faces into different categories"""
    
    def __init__(self):
        self.CATEGORIES = PROFESSION_CATEGORIES
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def extract_features(self, face_image):
        """
        Extract features from a face image
        
        Args:
            face_image: numpy array of face region
            
        Returns:
            numpy array: flattened features
        """
        # Resize to standard size
        face_resized = cv2.resize(face_image, (100, 100))
        
        # Convert to grayscale if needed
        if len(face_resized.shape) == 3:
            face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
        else:
            face_gray = face_resized
        
        # Extract multiple features
        features = []
        
        # 1. Histogram of Oriented Gradients (HOG) - simplified version
        features.extend(self._extract_hog_features(face_gray))
        
        # 2. Edge detection features
        edges = cv2.Canny(face_gray, 100, 200)
        features.extend([edges.mean(), edges.std(), edges.sum()])
        
        # 3. Color distribution (if color image)
        if len(face_image.shape) == 3:
            for channel in cv2.split(face_image):
                features.extend([channel.mean(), channel.std()])
        
        # 4. Histogram features
        hist = cv2.calcHist([face_gray], [0], None, [256], [0, 256])
        features.extend(hist.flatten()[:50])  # Use first 50 bins
        
        return np.array(features)
    
    def _extract_hog_features(self, image):
        """Extract basic HOG-like features"""
        # Simple gradient-based features
        gx = cv2.Sobel(image, cv2.CV_32F, 1, 0, ksize=3)
        gy = cv2.Sobel(image, cv2.CV_32F, 0, 1, ksize=3)
        
        features = [
            gx.mean(), gx.std(), gy.mean(), gy.std(),
            np.max(np.abs(gx)), np.max(np.abs(gy))
        ]
        
        return features
    
    def train(self, face_images, labels):
        """
        Train the classifier
        
        Args:
            face_images: list of face numpy arrays
            labels: list of category indices (0-5)
        """
        if len(face_images) != len(labels):
            raise ValueError("Number of images and labels must match")
        
        # Extract features from all faces
        features = np.array([self.extract_features(face) for face in face_images])
        
        # Scale features
        features_scaled = self.scaler.fit_transform(features)
        
        # Train classifier
        self.model.fit(features_scaled, labels)
        self.is_trained = True
        print(f"Classifier trained on {len(face_images)} samples")
    
    def predict(self, face_image):
        """
        Predict category for a face image
        
        Args:
            face_image: numpy array of face region
            
        Returns:
            tuple: (category_name, confidence_score)
        """
        if not self.is_trained:
            raise RuntimeError("Classifier must be trained before prediction")
        
        # Extract features
        features = self.extract_features(face_image)
        features_scaled = self.scaler.transform([features])
        
        # Get prediction and confidence
        prediction = self.model.predict(features_scaled)[0]
        probabilities = self.model.predict_proba(features_scaled)[0]
        confidence = np.max(probabilities)
        
        category_name = self.CATEGORIES[prediction]
        
        return category_name, confidence
    
    def save_model(self, filepath):
        """Save trained model"""
        if not self.is_trained:
            raise RuntimeError("Cannot save untrained model")
        
        model_data = {
            'model': self.model,
            'scaler': self.scaler
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"Model saved to {filepath}")
    
    def load_model(self, filepath):
        """Load pre-trained model"""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        
        # Load custom categories if available
        if 'categories' in model_data:
            self.CATEGORIES = model_data['categories']
        
        self.is_trained = True
        
        print(f"Model loaded from {filepath}")
