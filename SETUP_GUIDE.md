# 🚀 Setup Guide

## Prerequisites

- Python 3.8 or higher
- Webcam
- Windows/Linux/macOS

## Step-by-Step Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Dlib (if issues occur)

**Windows:**
```bash
pip install cmake
pip install dlib
```

**Linux:**
```bash
sudo apt-get install cmake
sudo apt-get install libboost-all-dev
pip install dlib
```

**macOS:**
```bash
brew install cmake
brew install boost
pip install dlib
```

### 3. Verify Installation

```bash
python -c "import cv2; import tensorflow; import dlib; print('All dependencies installed!')"
```

## Running the Application

### Option 1: Basic Combined App
```bash
python combined_app.py
```
Features: Emotion + Gaze + Basic Health Monitoring

### Option 2: Advanced Analytics
```bash
python advanced_analytics.py
```
Features: Everything + Data Logging + Analytics

### Option 3: Ultimate System
```bash
python ultimate_monitor.py
```
Features: Everything + Professional UI + Advanced Alerts

## Troubleshooting

### Camera Not Working
```python
# Test camera
python -c "import cv2; cap = cv2.VideoCapture(0); print('Camera OK' if cap.isOpened() else 'Camera Error')"
```

### Model Files Not Found
Ensure these files exist:
- `Face Detection/emotiondetector.json`
- `Face Detection/emotiondetector.h5`

### Dlib Installation Issues
Download pre-built wheel from:
https://github.com/z-mahmud22/Dlib_Windows_Python3.x

### Low FPS
- Reduce camera resolution in config.py
- Close other applications
- Use GPU acceleration if available

## Configuration

Edit `config.py` to customize:

```python
# Adjust blink rate threshold
BLINK_RATE_THRESHOLD = 15  # Change to your preference

# Camera settings
CAMERA_WIDTH = 1280  # Lower for better performance
CAMERA_HEIGHT = 720

# Alert timing
ALERT_COOLDOWN = 30  # Seconds between alerts
```

## First Run Checklist

- [ ] Python 3.8+ installed
- [ ] All dependencies installed
- [ ] Webcam connected and working
- [ ] Model files in correct location
- [ ] Good lighting for face detection
- [ ] Camera positioned at eye level

## Performance Tips

1. **Better Face Detection**: Ensure good lighting
2. **Faster Processing**: Lower camera resolution
3. **Accurate Gaze**: Look directly at camera during calibration
4. **Stable Tracking**: Keep head relatively still

## Quick Test

Run this to test all components:

```bash
# Test emotion detection
cd "Face Detection"
python realtimedetection.py

# Test gaze tracking
cd ../GazeTracking
python example.py

# Test combined system
cd ..
python combined_app.py
```

## Support

If you encounter issues:
1. Check error messages carefully
2. Verify all files are in correct locations
3. Ensure webcam permissions are granted
4. Try running individual components first

## Next Steps

After successful setup:
1. Run `ultimate_monitor.py` for best experience
2. Adjust settings in `config.py` as needed
3. Review session data in generated JSON files
4. Explore analytics features

---

**Ready to start monitoring! 🎉**
