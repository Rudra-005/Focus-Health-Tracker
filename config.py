# Configuration file for the monitoring system

# Health Monitoring Thresholds
BLINK_RATE_THRESHOLD = 15  # blinks per minute
ALERT_COOLDOWN = 30  # seconds between alerts
FOCUS_CHECK_INTERVAL = 1  # seconds

# Camera Settings
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS = 30

# Model Paths
EMOTION_MODEL_JSON = "Face Detection/emotiondetector.json"
EMOTION_MODEL_WEIGHTS = "Face Detection/emotiondetector.h5"

# Emotion Labels
EMOTION_LABELS = {
    0: 'Angry',
    1: 'Disgust',
    2: 'Fear',
    3: 'Happy',
    4: 'Neutral',
    5: 'Sad',
    6: 'Surprise'
}

# UI Colors (BGR format)
COLOR_EMOTION = (0, 255, 255)  # Cyan
COLOR_GAZE = (0, 255, 0)  # Green
COLOR_ALERT = (0, 0, 255)  # Red
COLOR_TEXT = (255, 255, 255)  # White
COLOR_FACE_BOX = (255, 0, 0)  # Blue

# Analytics Settings
EMOTION_LOG_INTERVAL = 10  # frames
GAZE_LOG_INTERVAL = 30  # frames
MAX_EMOTION_HISTORY = 100

# Session Data
SESSION_DATA_DIR = "sessions"
