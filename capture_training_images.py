"""
Webcam Image Capture Script
Automatically captures training images for a specific profession
"""

import cv2
import time
from pathlib import Path

def capture_training_images(profession='Engineer', num_images=20, delay=1):
    """
    Capture training images from webcam
    
    Args:
        profession: Profession name (folder name)
        num_images: Number of images to capture
        delay: Delay between captures in seconds
    """
    # Create profession directory
    training_dir = Path('data/training_images') / profession
    training_dir.mkdir(parents=True, exist_ok=True)
    
    # Count existing images
    existing_images = list(training_dir.glob('*.jpg'))
    start_index = len(existing_images)
    
    print("=" * 70)
    print(f"📸 CAPTURING TRAINING IMAGES FOR: {profession.upper()}")
    print("=" * 70)
    print()
    print(f"Profession folder: {training_dir}")
    print(f"Existing images: {len(existing_images)}")
    print(f"Will capture: {num_images} more images")
    print(f"Total after: {len(existing_images) + num_images}")
    print()
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open webcam!")
        return False
    
    print("🎥 Webcam opened successfully")
    print()
    print("INSTRUCTIONS:")
    print("  • Position your face in the center of the frame")
    print("  • Try different angles and expressions")
    print("  • Make sure lighting is good")
    print("  • Press 'Q' to skip/stop early")
    print()
    
    # Load face detector
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    captured = 0
    frame_count = 0
    last_capture_time = time.time()
    
    print(f"Starting capture in 3 seconds...")
    time.sleep(3)
    print()
    
    while captured < num_images:
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Error reading frame")
            break
        
        # Flip frame for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Detect faces
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        
        # Draw face detection boxes
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # Display status
        status_text = f"Captured: {captured}/{num_images}"
        cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        progress = int((captured / num_images) * 100)
        progress_text = f"Progress: {progress}%"
        cv2.putText(frame, progress_text, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        if len(faces) > 0:
            cv2.putText(frame, "Face detected - Ready to capture", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "No face detected", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # Display frame
        cv2.imshow(f'Capturing {profession} Images - Press Q to Stop', frame)
        
        # Check for key press
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == ord('Q'):
            print(f"\n⏹️ Stopped early. Captured {captured} images.")
            break
        
        # Capture image at intervals if face is detected
        current_time = time.time()
        if len(faces) > 0 and (current_time - last_capture_time) >= delay:
            if len(faces) > 0:
                # Use largest face
                largest_face = max(faces, key=lambda f: f[2] * f[3])
                x, y, w, h = largest_face
                
                # Save the full frame (better for training)
                img_path = training_dir / f'{profession.lower()}_{start_index + captured:03d}.jpg'
                cv2.imwrite(str(img_path), frame)
                
                captured += 1
                last_capture_time = current_time
                
                print(f"  ✓ Saved image {captured}/{num_images}: {img_path.name}")
    
    # Release resources
    cap.release()
    cv2.destroyAllWindows()
    
    print()
    print("=" * 70)
    print("✅ CAPTURE COMPLETE!")
    print("=" * 70)
    print()
    print(f"Saved {captured} images to: {training_dir}")
    print(f"Total images for {profession}: {start_index + captured}")
    print()
    print("Next steps:")
    print()
    print("1. Review the captured images (optional)")
    print()
    print("2. Retrain the model:")
    print("   python main.py train")
    print()
    print("3. Test the improved detection:")
    print("   python main.py webcam --duration 30")
    print()
    
    return True

def main():
    print()
    print("╔" + "=" * 68 + "╗")
    print("║" + " TRAINING IMAGE CAPTURE TOOL ".center(68) + "║")
    print("╚" + "=" * 68 + "╝")
    print()
    
    # Get profession from user
    profession = input("Enter profession name (default: Engineer): ").strip()
    if not profession:
        profession = 'Engineer'
    
    # Get number of images
    num_str = input("Number of images to capture (default: 20): ").strip()
    try:
        num_images = int(num_str) if num_str else 20
    except ValueError:
        num_images = 20
    
    # Get delay between captures
    delay_str = input("Delay between captures in seconds (default: 1): ").strip()
    try:
        delay = float(delay_str) if delay_str else 1
    except ValueError:
        delay = 1
    
    print()
    
    # Capture images
    success = capture_training_images(profession, num_images, delay)
    
    if success:
        print("🎉 Images captured successfully!")
    else:
        print("❌ Error during capture")

if __name__ == '__main__':
    main()
