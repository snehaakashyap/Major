#!/usr/bin/env python3
"""
Real-time Camera Blink Detection Demo
Run this to see the improved blink detection in action!
"""

import cv2
import numpy as np
import time

class RealTimeBlinkDetector:
    """Real-time blink detection with improved logic"""
    
    def __init__(self):
        # Initialize cascades
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        
        # Blink tracking
        self.blink_start_time = 0
        self.is_currently_blinking = False
        self.last_blink_time = 0
        self.blink_count = 0
        
        # Thresholds
        self.natural_blink_max = 0.3    # 300ms
        self.intentional_blink_min = 0.6  # 600ms
        self.double_blink_window = 0.5   # 500ms
        
        # Status display
        self.status_text = "Looking for face..."
        self.status_color = (255, 255, 255)
        
    def detect_blink_improved(self, frame):
        """Improved blink detection logic"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        
        eyes_detected = False
        current_time = time.time()
        
        for (x, y, w, h) in faces:
            # Draw face
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            
            # Eye detection in upper half of face
            roi_gray = gray[y:y + h//2, x:x + w]
            eyes = self.eye_cascade.detectMultiScale(roi_gray)
            
            if len(eyes) >= 2:
                eyes_detected = True
                
                # Draw eyes
                for (ex, ey, ew, eh) in eyes:
                    cv2.rectangle(frame, (x + ex, y + ey), (x + ex + ew, y + ey + eh), (0, 255, 0), 2)
                
                # Check if currently blinking (eyes not detected clearly)
                if len(eyes) < 2 or self.eyes_are_closed(eyes):
                    if not self.is_currently_blinking:
                        # Start of blink
                        self.is_currently_blinking = True
                        self.blink_start_time = current_time
                        self.status_text = "Blink detected - timing..."
                        self.status_color = (0, 255, 255)  # Yellow
                else:
                    if self.is_currently_blinking:
                        # End of blink
                        blink_duration = current_time - self.blink_start_time
                        self.is_currently_blinking = False
                        
                        # Analyze blink type
                        if blink_duration < self.natural_blink_max:
                            self.status_text = f"Natural blink ({blink_duration:.2f}s) - No action"
                            self.status_color = (0, 255, 0)  # Green
                            
                        elif blink_duration > self.intentional_blink_min:
                            self.status_text = f"INTENTIONAL BLINK ({blink_duration:.2f}s) - STOP!"
                            self.status_color = (0, 0, 255)  # Red
                            
                            # Check for double blink
                            if self.check_double_blink(current_time):
                                self.status_text = f"DOUBLE BLINK ({blink_duration:.2f}s) - STOP!"
                                self.status_color = (0, 0, 255)  # Red
                            
                        else:
                            self.status_text = f"Unclear blink ({blink_duration:.2f}s) - No action"
                            self.status_color = (255, 255, 0)  # Cyan
                        
                        self.last_blink_time = current_time
                
                break
        
        if not eyes_detected:
            self.status_text = "No eyes detected - look at camera"
            self.status_color = (255, 255, 255)  # White
        
        return frame
    
    def eyes_are_closed(self, eyes):
        """Simple heuristic to detect if eyes are closed"""
        # If we detect fewer than 2 clear eyes, consider it a blink
        if len(eyes) < 2:
            return True
        
        # Check eye sizes (closed eyes are typically smaller)
        total_eye_area = sum([ew * eh for _, _, ew, eh in eyes])
        if total_eye_area < 500:  # Threshold for closed eyes
            return True
        
        return False
    
    def check_double_blink(self, current_time):
        """Check if this is a double blink"""
        if self.last_blink_time > 0:
            time_between = current_time - self.last_blink_time
            if time_between < self.double_blink_window:
                self.blink_count += 1
                if self.blink_count >= 2:
                    self.blink_count = 0
                    return True
            else:
                self.blink_count = 0
        return False

def main():
    """Main camera demo"""
    print("🎯 IMPROVED BLINK DETECTION CAMERA DEMO")
    print("=" * 50)
    print("Instructions:")
    print("• Look at the camera")
    print("• Blink naturally (short) = No action")
    print("• Blink intentionally (long >0.6s) = STOP!")
    print("• Double blink quickly = STOP!")
    print("• Press 'q' to quit")
    print("=" * 50)
    
    # Initialize detector and camera
    detector = RealTimeBlinkDetector()
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open camera")
        return
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("❌ Error: Could not read frame")
                break
            
            # Detect blinks
            frame = detector.detect_blink_improved(frame)
            
            # Display status
            cv2.putText(frame, detector.status_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, detector.status_color, 2)
            
            # Display instructions
            cv2.putText(frame, "Natural blink: No action", (10, frame.shape[0] - 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            cv2.putText(frame, "Long blink (>0.6s): STOP!", (10, frame.shape[0] - 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
            cv2.putText(frame, "Double blink: STOP!", (10, frame.shape[0] - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
            
            # Show frame
            cv2.imshow('Improved Blink Detection', frame)
            
            # Handle key press
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
    
    except KeyboardInterrupt:
        print("\n🛑 Stopped by user")
    
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("✅ Demo completed!")

if __name__ == "__main__":
    main()



