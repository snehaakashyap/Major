#!/usr/bin/env python3
"""
Simple camera test to verify OpenCV is working
"""

try:
    import cv2
    print("✅ OpenCV imported successfully!")
    print(f"OpenCV version: {cv2.__version__}")
    
    # Try to open camera
    cap = cv2.VideoCapture(0)
    
    if cap.isOpened():
        print("✅ Camera is available!")
        
        # Take a single frame
        ret, frame = cap.read()
        if ret:
            print("✅ Successfully captured frame!")
            print(f"Frame shape: {frame.shape}")
        else:
            print("❌ Could not capture frame")
            
        cap.release()
    else:
        print("❌ Could not open camera")
        
except ImportError as e:
    print(f"❌ Failed to import OpenCV: {e}")
except Exception as e:
    print(f"❌ Error: {e}")

print("\nTest completed!")


