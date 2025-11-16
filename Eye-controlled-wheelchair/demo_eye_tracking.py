#!/usr/bin/env python3
"""
Eye-Controlled Wheelchair Demo
This is a simplified demonstration of how the eye tracking system works.
Since we're having dependency issues, this shows the logic flow.
"""

import time
import random

class MockEyeTracker:
    """Mock eye tracker for demonstration purposes"""
    
    def __init__(self):
        self.current_direction = "center"
        self.is_blinking = False
        
    def detect_eye_movement(self):
        """Simulate eye movement detection"""
        # Randomly simulate different eye movements
        movements = ["left", "right", "center", "blink"]
        weights = [0.2, 0.2, 0.5, 0.1]  # More likely to look center
        
        movement = random.choices(movements, weights=weights)[0]
        
        if movement == "blink":
            self.is_blinking = True
            return "blink"
        else:
            self.is_blinking = False
            self.current_direction = movement
            return movement

class MockFirebase:
    """Mock Firebase for demonstration"""
    
    def __init__(self):
        self.data = {"Position": "Null"}
        
    def update(self, data):
        """Simulate Firebase update"""
        self.data.update(data)
        print(f"🔥 Firebase Updated: {data}")
        
    def get_data(self):
        return self.data

class MockWheelchair:
    """Mock wheelchair controller"""
    
    def __init__(self):
        self.left_motor = False
        self.right_motor = False
        
    def control_motors(self, command):
        """Simulate motor control"""
        if command == "Left":
            self.left_motor = False
            self.right_motor = True
            print("🔄 Wheelchair: Turning LEFT (Right motor ON)")
            
        elif command == "Right":
            self.left_motor = True
            self.right_motor = False
            print("🔄 Wheelchair: Turning RIGHT (Left motor ON)")
            
        elif command == "Center":
            self.left_motor = True
            self.right_motor = True
            print("🔄 Wheelchair: Going STRAIGHT (Both motors ON)")
            
        elif command == "Stop":
            self.left_motor = False
            self.right_motor = False
            print("🛑 Wheelchair: STOPPED (Both motors OFF)")
            
        print(f"   Motor Status - Left: {self.left_motor}, Right: {self.right_motor}")

def main():
    """Main demonstration function"""
    print("=" * 60)
    print("🎯 EYE-CONTROLLED WHEELCHAIR DEMONSTRATION")
    print("=" * 60)
    print()
    print("This demo shows how the eye tracking system works:")
    print("• Look LEFT → Wheelchair turns left")
    print("• Look RIGHT → Wheelchair turns right") 
    print("• Look CENTER → Wheelchair goes straight")
    print("• BLINK → Wheelchair stops")
    print()
    print("Press Ctrl+C to stop the demo")
    print("=" * 60)
    print()
    
    # Initialize components
    eye_tracker = MockEyeTracker()
    firebase = MockFirebase()
    wheelchair = MockWheelchair()
    
    try:
        frame_count = 0
        while True:
            frame_count += 1
            
            # Step 1: Eye Detection
            print(f"📹 Frame {frame_count}: Detecting eye movement...")
            movement = eye_tracker.detect_eye_movement()
            
            # Step 2: Determine Command
            if movement == "blink":
                command = "Stop"
                print("👁️  Detected: BLINKING")
            elif movement == "left":
                command = "Left"
                print("👁️  Detected: Looking LEFT")
            elif movement == "right":
                command = "Right"
                print("👁️  Detected: Looking RIGHT")
            elif movement == "center":
                command = "Center"
                print("👁️  Detected: Looking CENTER")
            
            # Step 3: Send to Firebase
            print(f"📡 Sending command: '{command}' to Firebase...")
            firebase.update({"Position": command})
            
            # Step 4: Control Wheelchair
            print("🎮 NodeMCU receiving command from Firebase...")
            wheelchair.control_motors(command)
            
            print("-" * 40)
            time.sleep(2)  # Wait 2 seconds between frames
            
    except KeyboardInterrupt:
        print("\n🛑 Demo stopped by user")
        print("✅ Thank you for watching the Eye-Controlled Wheelchair Demo!")

if __name__ == "__main__":
    main()


