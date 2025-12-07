# 🎯 AI-Powered Health & Emotion Monitoring System

A comprehensive real-time monitoring system combining facial emotion detection, eye gaze tracking, and health monitoring with intelligent alerts.

## 🌟 Features

### Core Capabilities
- **Real-time Emotion Detection**: Detects 7 emotions (Angry, Disgust, Fear, Happy, Neutral, Sad, Surprise)
- **Eye Gaze Tracking**: Tracks eye movement direction (Left, Right, Center)
- **Pupil Detection**: Real-time pupil coordinate tracking
- **Blink Rate Monitoring**: Tracks blinks per minute
- **Health Alerts**: Automatic alerts when blink rate < 15/min
- **Focus Time Tracking**: Monitors screen focus duration
- **Session Analytics**: Comprehensive statistics and data logging

### Advanced Features
- Session data export (JSON format)
- Emotion distribution analytics
- Gaze pattern analysis
- Real-time health monitoring
- Visual overlay with statistics

## 🚀 Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Run Basic Application

```bash
python combined_app.py
```

### Run Advanced Analytics Version

```bash
python advanced_analytics.py
```

## 📊 Applications

- **Digital Wellbeing**: Monitor screen time and eye health
- **Productivity Tracking**: Analyze focus patterns
- **Mental Health**: Track emotional states over time
- **Accessibility**: Gaze-based interaction systems
- **Research**: Collect behavioral data

## 🎮 Controls

- **Q**: Quit application
- **R**: Reset statistics (basic app)
- **S**: Save session data (advanced app)

## 📁 Project Structure

```
Face Detection/
├── combined_app.py          # Main application
├── advanced_analytics.py    # Advanced version with analytics
├── Face Detection/          # Emotion detection module
│   ├── emotiondetector.json
│   ├── emotiondetector.h5
│   └── realtimedetection.py
└── GazeTracking/           # Gaze tracking module
    └── gaze_tracking/
```

## 🏆 Hackathon Highlights

- Combines 2 complex AI systems seamlessly
- Real-time health monitoring with alerts
- Professional UI with statistics overlay
- Data logging for further analysis
- Practical applications in health & productivity

## 📝 Requirements

- Python 3.8+
- TensorFlow/Keras
- OpenCV
- Dlib
- NumPy

## 🔧 Technical Details

- Uses CNN for emotion classification
- Haar Cascade for face detection
- Dlib for facial landmark detection
- Real-time video processing at 30 FPS

## 👥 Use Cases

1. **Office Workers**: Monitor eye strain and take breaks
2. **Students**: Track focus during study sessions
3. **Gamers**: Monitor engagement and fatigue
4. **Researchers**: Collect emotion and attention data

## 📈 Future Enhancements

- Multi-face tracking
- Cloud data sync
- Mobile app integration
- AI-powered recommendations
- Fatigue detection algorithms

---

**Built with ❤️ for improving digital wellbeing**
