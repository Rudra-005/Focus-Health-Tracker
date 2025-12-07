"""
Demo Script for Hackathon Presentation
Shows all features in an impressive way
"""

import cv2
import time
import sys
import os

def print_banner(text):
    print("\n" + "="*80)
    print(text.center(80))
    print("="*80 + "\n")

def demo_intro():
    print_banner("AI-POWERED HEALTH & EMOTION MONITORING SYSTEM")
    print("🎯 HACKATHON PROJECT DEMONSTRATION\n")
    
    features = [
        ("🧠 Emotion Detection", "7 emotions in real-time"),
        ("👁️  Gaze Tracking", "Eye movement & pupil detection"),
        ("💓 Health Monitoring", "Blink rate & stress analysis"),
        ("🔔 Smart Alerts", "Automatic health warnings"),
        ("📊 Analytics", "Session insights & data export"),
        ("🎨 Professional UI", "Modern, intuitive interface")
    ]
    
    print("KEY FEATURES:\n")
    for feature, desc in features:
        print(f"  {feature:25} → {desc}")
    
    print("\n" + "-"*80)
    print("APPLICATIONS:")
    print("  • Digital Wellbeing & Eye Health")
    print("  • Productivity & Focus Tracking")
    print("  • Mental Health Monitoring")
    print("  • Research & Data Collection")
    print("-"*80)
    
    input("\nPress ENTER to start the demonstration...")

def demo_test_components():
    print_banner("TESTING SYSTEM COMPONENTS")
    
    components = [
        ("Camera", "cv2"),
        ("TensorFlow", "tensorflow"),
        ("Keras", "keras"),
        ("Dlib", "dlib"),
        ("NumPy", "numpy")
    ]
    
    print("Checking dependencies...\n")
    for name, module in components:
        try:
            __import__(module)
            print(f"  ✓ {name:20} OK")
            time.sleep(0.3)
        except ImportError:
            print(f"  ✗ {name:20} MISSING")
    
    print("\n" + "-"*80)
    print("Testing webcam...")
    cap = cv2.VideoCapture(0)
    if cap.isOpened():
        print("  ✓ Webcam detected and ready")
        cap.release()
    else:
        print("  ✗ Webcam not found")
    
    print("-"*80)
    input("\nPress ENTER to continue...")

def demo_features():
    print_banner("FEATURE SHOWCASE")
    
    print("1. EMOTION DETECTION")
    print("   • Detects: Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise")
    print("   • Real-time CNN-based classification")
    print("   • Tracks emotion history and patterns\n")
    
    print("2. GAZE TRACKING")
    print("   • Direction: Left, Right, Center")
    print("   • Pupil coordinates for both eyes")
    print("   • Blink detection with timing\n")
    
    print("3. HEALTH MONITORING")
    print("   • Blink rate: Tracks blinks per minute")
    print("   • Alert threshold: < 15 blinks/min")
    print("   • Focus time: Measures screen attention")
    print("   • Stress level: Based on emotion patterns\n")
    
    print("4. SMART ALERTS")
    print("   • Low blink rate warning (eye strain)")
    print("   • High stress detection")
    print("   • 20-20-20 rule reminders")
    print("   • Customizable thresholds\n")
    
    print("5. ANALYTICS & INSIGHTS")
    print("   • Real-time statistics overlay")
    print("   • Emotion distribution charts")
    print("   • Gaze pattern analysis")
    print("   • Session data export (JSON)\n")
    
    input("Press ENTER to launch the application...")

def launch_app():
    print_banner("LAUNCHING APPLICATION")
    print("Starting Ultimate Monitoring System...\n")
    
    print("LIVE DEMO TIPS:")
    print("  • Ensure good lighting for best results")
    print("  • Look at different directions to show gaze tracking")
    print("  • Make different facial expressions to show emotion detection")
    print("  • Blink naturally to demonstrate blink tracking")
    print("  • Wait 1+ minute to see health alerts\n")
    
    print("CONTROLS:")
    print("  Q - Quit")
    print("  R - Reset statistics")
    print("  S - Save session data\n")
    
    print("-"*80)
    input("Press ENTER to start (or Ctrl+C to cancel)...")
    
    # Launch the ultimate monitor
    os.system("python ultimate_monitor.py")

def main():
    try:
        demo_intro()
        demo_test_components()
        demo_features()
        launch_app()
        
        print_banner("DEMONSTRATION COMPLETE")
        print("Thank you for watching!")
        print("\nFor more information, check:")
        print("  • README.md - Project overview")
        print("  • FEATURES.md - Complete feature list")
        print("  • SETUP_GUIDE.md - Installation instructions")
        
    except KeyboardInterrupt:
        print("\n\nDemo cancelled by user.")
    except Exception as e:
        print(f"\n\nError: {e}")

if __name__ == "__main__":
    main()
