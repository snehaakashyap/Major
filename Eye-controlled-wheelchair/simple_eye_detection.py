#!/usr/bin/env python3
"""
Simple Eye Movement Detection using ONLY OpenCV (No dlib required)
This shows basic face and eye detection without the complex 68-point facial landmarks
"""

import cv2
import numpy as np

def detect_eye_movement(frame):
    """
    Simple eye movement detection using OpenCV Haar Cascades
    This is a basic version - not as accurate as dlib but works without extra dependencies
    """
    
    # Convert to grayscale for better detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Load face cascade (built into OpenCV)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    movement_detected = "No face detected"
    eye_centers = []
    
    for (x, y, w, h) in faces:
        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        
        # Region of interest for eyes (upper half of face)
        roi_gray = gray[y:y + h//2, x:x + w]
        roi_color = frame[y:y + h//2, x:x + w]
        
        # Detect eyes
        eyes = eye_cascade.detectMultiScale(roi_gray)
        
        if len(eyes) >= 2:  # Need at least 2 eyes
            # Sort eyes by x-coordinate (left to right)
            eyes = sorted(eyes, key=lambda x: x[0])
            
            # Draw rectangles around eyes
            for i, (ex, ey, ew, eh) in enumerate(eyes):
                cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
                
                # Calculate eye center
                eye_center_x = x + ex + ew//2
                eye_center_y = y + ey + eh//2
                eye_centers.append((eye_center_x, eye_center_y))
                
                # Draw eye center
                cv2.circle(frame, (eye_center_x, eye_center_y), 3, (0, 0, 255), -1)
                
                # Label eyes
                cv2.putText(frame, f"Eye {i+1}", (x + ex, y + ey - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
            # Determine movement based on eye positions
            if len(eye_centers) == 2:
                left_eye, right_eye = eye_centers
                
                # Calculate average eye position
                avg_x = (left_eye[0] + right_eye[0]) // 2
                avg_y = (left_eye[1] + right_eye[1]) // 2
                
                # Draw line connecting eyes
                cv2.line(frame, left_eye, right_eye, (255, 255, 0), 2)
                
                # Determine movement (this is simplified logic)
                face_center_x = x + w//2
                face_center_y = y + h//2
                
                # Calculate relative position
                relative_x = avg_x - face_center_x
                
                # Simple movement detection
                if relative_x < -20:
                    movement_detected = "Looking LEFT"
                    cv2.putText(frame, "LEFT", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                elif relative_x > 20:
                    movement_detected = "Looking RIGHT" 
                    cv2.putText(frame, "RIGHT", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                else:
                    movement_detected = "Looking CENTER"
                    cv2.putText(frame, "CENTER", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                # Draw center point
                cv2.circle(frame, (face_center_x, face_center_y), 5, (255, 0, 255), -1)
                
        else:
            movement_detected = f"Found {len(eyes)} eye(s) - need 2 for detection"
    
    return movement_detected

def main():
    """Main function to run eye detection"""
    print("🎯 Simple Eye Movement Detection (OpenCV Only)")
    print("=" * 50)
    print("This version uses only OpenCV - no dlib required!")
    print("Press 'q' to quit, 's' to take screenshot")
    print("=" * 50)
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open camera")
        return
    
    print("✅ Camera opened successfully!")
    
    try:
        while True:
            # Capture frame
            ret, frame = cap.read()
            if not ret:
                print("❌ Error: Could not read frame")
                break
            
            # Detect eye movement
            movement = detect_eye_movement(frame)
            
            # Display movement info
            cv2.putText(frame, f"Movement: {movement}", (10, frame.shape[0] - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Show frame
            cv2.imshow('Eye Movement Detection', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):
                cv2.imwrite('eye_detection_screenshot.jpg', frame)
                print("📸 Screenshot saved as 'eye_detection_screenshot.jpg'")
    
    except KeyboardInterrupt:
        print("\n🛑 Stopped by user")
    
    finally:
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        print("✅ Camera released and windows closed")

if __name__ == "__main__":
    main()


