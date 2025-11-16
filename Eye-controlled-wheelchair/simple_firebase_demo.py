#!/usr/bin/env python3
"""
Simple Firebase Demo - Shows how to send eye movement data to Firebase
This demonstrates the Firebase integration part without complex eye tracking
"""

import time
import random

# Mock Firebase simulation (since we can't install pyrebase easily)
class MockFirebase:
    def __init__(self):
        self.data = {"Position": "Null"}
        print("🔥 Mock Firebase initialized")
    
    def update(self, data):
        """Simulate sending data to Firebase"""
        self.data.update(data)
        print(f"📡 SENDING TO FIREBASE: {data}")
        print(f"   Database now contains: {self.data}")
        
        # Simulate what NodeMCU would receive
        command = data.get("Position", "Unknown")
        print(f"🎮 NodeMCU would receive: '{command}'")
        
        if command == "Left":
            print("   → Wheelchair turns LEFT")
        elif command == "Right":
            print("   → Wheelchair turns RIGHT")
        elif command == "Center":
            print("   → Wheelchair goes STRAIGHT")
        elif command == "Stop":
            print("   → Wheelchair STOPS")
        
        print("-" * 40)

def simulate_eye_movements():
    """Simulate different eye movements and send to Firebase"""
    
    print("🎯 EYE MOVEMENT → FIREBASE → WHEELCHAIR DEMO")
    print("=" * 50)
    print("This shows how eye movements get sent to Firebase")
    print("=" * 50)
    
    # Initialize Firebase
    firebase = MockFirebase()
    
    # Simulate different eye movements
    movements = [
        ("Looking straight ahead", "Center"),
        ("Looking to the left", "Left"), 
        ("Looking to the right", "Right"),
        ("Blinking (stop signal)", "Stop"),
        ("Looking straight again", "Center"),
        ("Looking left again", "Left"),
        ("Blinking to stop", "Stop"),
    ]
    
    for description, command in movements:
        print(f"👁️  User action: {description}")
        time.sleep(1)  # Simulate processing time
        
        # Send to Firebase
        firebase.update({"Position": command})
        time.sleep(2)  # Wait between commands
    
    print("\n✅ Demo completed!")
    print("This is exactly how the real system works:")
    print("1. OpenCV detects eye movement")
    print("2. Python sends command to Firebase") 
    print("3. NodeMCU reads from Firebase")
    print("4. NodeMCU controls wheelchair motors")

def show_firebase_config():
    """Show the Firebase configuration used in the real code"""
    
    print("\n🔧 FIREBASE CONFIGURATION:")
    print("=" * 40)
    
    config = {
        "apiKey": "AIzaSyBuJAiqLUOyBcEZFX9-GbFpYpO2CSyTsL8",
        "authDomain": "nodemcu-6a1b8.firebaseapp.com", 
        "databaseURL": "https://nodemcu-6a1b8-default-rtdb.firebaseio.com",
        "projectId": "nodemcu-6a1b8",
        "storageBucket": "nodemcu-6a1b8.appspot.com",
        "messagingSenderId": "578188294320",
        "appId": "1:578188294320:web:8028e229c90a3dfc7b2375"
    }
    
    for key, value in config.items():
        print(f"{key}: {value}")
    
    print("\n📝 This config connects to a real Firebase project!")
    print("The NodeMCU uses this same config to read the data.")

if __name__ == "__main__":
    simulate_eye_movements()
    show_firebase_config()



