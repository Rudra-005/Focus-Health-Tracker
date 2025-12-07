import streamlit as st
import cv2
from keras.models import model_from_json
import numpy as np
import sys
import os
import time
from datetime import datetime
from collections import Counter
import json

sys.path.append(os.path.join(os.path.dirname(__file__), 'GazeTracking'))
from gaze_tracking import GazeTracking

# Page config
st.set_page_config(
    page_title="AI Health Monitor",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF4B4B;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .alert-box {
        background-color: #ff4444;
        padding: 15px;
        border-radius: 10px;
        color: white;
        font-weight: bold;
        text-align: center;
        margin: 10px 0;
    }
    .success-box {
        background-color: #00C851;
        padding: 15px;
        border-radius: 10px;
        color: white;
        font-weight: bold;
        text-align: center;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'monitoring' not in st.session_state:
    st.session_state.monitoring = False
if 'blink_count' not in st.session_state:
    st.session_state.blink_count = 0
if 'start_time' not in st.session_state:
    st.session_state.start_time = time.time()
if 'emotion_history' not in st.session_state:
    st.session_state.emotion_history = []
if 'gaze_history' not in st.session_state:
    st.session_state.gaze_history = []
if 'was_blinking' not in st.session_state:
    st.session_state.was_blinking = False
if 'focus_time' not in st.session_state:
    st.session_state.focus_time = 0
if 'last_focus_check' not in st.session_state:
    st.session_state.last_focus_check = time.time()

@st.cache_resource
def load_models():
    # Load emotion model
    json_file = open("Face Detection/emotiondetector.json", "r")
    model_json = json_file.read()
    json_file.close()
    emotion_model = model_from_json(model_json)
    emotion_model.load_weights("Face Detection/emotiondetector.h5")
    
    # Face cascade
    haar_file = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(haar_file)
    
    # Gaze tracking
    gaze = GazeTracking()
    
    return emotion_model, face_cascade, gaze

def extract_features(image):
    feature = np.array(image)
    feature = feature.reshape(1, 48, 48, 1)
    return feature / 255.0

def get_blink_rate():
    elapsed_minutes = (time.time() - st.session_state.start_time) / 60
    if elapsed_minutes > 0:
        return st.session_state.blink_count / elapsed_minutes
    return 0

def get_emotion_stats():
    if not st.session_state.emotion_history:
        return {}
    counter = Counter(st.session_state.emotion_history)
    total = len(st.session_state.emotion_history)
    return {emotion: (count/total)*100 for emotion, count in counter.items()}

def get_gaze_stats():
    if not st.session_state.gaze_history:
        return {}
    counter = Counter(st.session_state.gaze_history)
    total = len(st.session_state.gaze_history)
    return {direction: (count/total)*100 for direction, count in counter.items()}

def reset_stats():
    st.session_state.blink_count = 0
    st.session_state.start_time = time.time()
    st.session_state.emotion_history = []
    st.session_state.gaze_history = []
    st.session_state.was_blinking = False
    st.session_state.focus_time = 0
    st.session_state.last_focus_check = time.time()

def save_session():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_data = {
        'timestamp': timestamp,
        'blink_count': st.session_state.blink_count,
        'blink_rate': get_blink_rate(),
        'session_duration': (time.time() - st.session_state.start_time) / 60,
        'emotion_distribution': get_emotion_stats(),
        'gaze_distribution': get_gaze_stats(),
        'focus_time': st.session_state.focus_time / 60
    }
    
    filename = f"session_{timestamp}.json"
    with open(filename, 'w') as f:
        json.dump(session_data, f, indent=2)
    
    return filename

# Main app
st.markdown('<h1 class="main-header">🎯 AI Health & Emotion Monitor</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    
    if st.button("▶️ Start Monitoring" if not st.session_state.monitoring else "⏸️ Stop Monitoring", 
                 use_container_width=True):
        st.session_state.monitoring = not st.session_state.monitoring
    
    if st.button("🔄 Reset Statistics", use_container_width=True):
        reset_stats()
        st.success("Statistics reset!")
    
    if st.button("💾 Save Session", use_container_width=True):
        filename = save_session()
        st.success(f"Saved to {filename}")
    
    st.divider()
    
    st.header("📊 Settings")
    blink_threshold = st.slider("Blink Rate Threshold", 10, 25, 15)
    show_analytics = st.checkbox("Show Analytics", value=True)
    show_pupil_coords = st.checkbox("Show Pupil Coordinates", value=True)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📹 Live Feed")
    video_placeholder = st.empty()
    
with col2:
    st.subheader("📈 Live Statistics")
    
    # Metrics
    metric_col1, metric_col2 = st.columns(2)
    with metric_col1:
        blinks_metric = st.empty()
        emotion_metric = st.empty()
    with metric_col2:
        blink_rate_metric = st.empty()
        gaze_metric = st.empty()
    
    session_time_metric = st.empty()
    focus_time_metric = st.empty()
    
    # Alert placeholder
    alert_placeholder = st.empty()
    
    # Analytics
    if show_analytics:
        st.divider()
        st.subheader("📊 Analytics")
        emotion_chart = st.empty()
        gaze_chart = st.empty()

# Video processing
if st.session_state.monitoring:
    emotion_model, face_cascade, gaze = load_models()
    labels = {0: 'Angry', 1: 'Disgust', 2: 'Fear', 3: 'Happy', 4: 'Neutral', 5: 'Sad', 6: 'Surprise'}
    
    cap = cv2.VideoCapture(0)
    
    frame_count = 0
    
    while st.session_state.monitoring:
        ret, frame = cap.read()
        if not ret:
            st.error("Failed to access webcam")
            break
        
        frame_count += 1
        
        # Gaze tracking
        gaze.refresh(frame)
        annotated_frame = gaze.annotated_frame()
        
        # Face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        current_emotion = "No Face"
        current_gaze = "Unknown"
        
        # Emotion detection
        for (x, y, w, h) in faces:
            face_img = gray[y:y+h, x:x+w]
            cv2.rectangle(annotated_frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            face_img = cv2.resize(face_img, (48, 48))
            img = extract_features(face_img)
            pred = emotion_model.predict(img, verbose=0)
            current_emotion = labels[pred.argmax()]
            
            if frame_count % 10 == 0:
                st.session_state.emotion_history.append(current_emotion)
                if len(st.session_state.emotion_history) > 100:
                    st.session_state.emotion_history.pop(0)
            
            cv2.putText(annotated_frame, current_emotion, (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        
        # Gaze processing
        if gaze.is_blinking():
            current_gaze = "Blinking"
            if not st.session_state.was_blinking:
                st.session_state.blink_count += 1
            st.session_state.was_blinking = True
        else:
            st.session_state.was_blinking = False
            if gaze.is_right():
                current_gaze = "Right"
            elif gaze.is_left():
                current_gaze = "Left"
            elif gaze.is_center():
                current_gaze = "Center"
                current_time = time.time()
                st.session_state.focus_time += current_time - st.session_state.last_focus_check
                st.session_state.last_focus_check = current_time
            else:
                current_gaze = "Unknown"
        
        if frame_count % 30 == 0:
            st.session_state.gaze_history.append(current_gaze)
            if len(st.session_state.gaze_history) > 100:
                st.session_state.gaze_history.pop(0)
        
        # Pupil coordinates
        if show_pupil_coords:
            left_pupil = gaze.pupil_left_coords()
            right_pupil = gaze.pupil_right_coords()
            cv2.putText(annotated_frame, f"L: {left_pupil}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            cv2.putText(annotated_frame, f"R: {right_pupil}", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Display frame
        annotated_frame = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
        video_placeholder.image(annotated_frame, channels="RGB", use_container_width=True)
        
        # Update metrics
        blink_rate = get_blink_rate()
        elapsed_minutes = (time.time() - st.session_state.start_time) / 60
        focus_minutes = st.session_state.focus_time / 60
        
        blinks_metric.metric("Total Blinks", st.session_state.blink_count)
        blink_rate_metric.metric("Blink Rate", f"{blink_rate:.1f}/min")
        emotion_metric.metric("Emotion", current_emotion)
        gaze_metric.metric("Gaze", current_gaze)
        session_time_metric.metric("Session Time", f"{elapsed_minutes:.1f} min")
        focus_time_metric.metric("Focus Time", f"{focus_minutes:.1f} min")
        
        # Health alert
        if elapsed_minutes >= 1 and blink_rate < blink_threshold:
            alert_placeholder.markdown(
                f'<div class="alert-box">⚠️ LOW BLINK RATE: {blink_rate:.1f}/min - TAKE A BREAK!</div>',
                unsafe_allow_html=True
            )
        else:
            alert_placeholder.markdown(
                '<div class="success-box">✅ Blink rate is healthy</div>',
                unsafe_allow_html=True
            )
        
        # Analytics charts
        if show_analytics:
            emotion_stats = get_emotion_stats()
            if emotion_stats:
                emotion_chart.bar_chart(emotion_stats)
            
            gaze_stats = get_gaze_stats()
            if gaze_stats:
                gaze_chart.bar_chart(gaze_stats)
        
        time.sleep(0.03)  # ~30 FPS
    
    cap.release()
else:
    st.info("👆 Click 'Start Monitoring' in the sidebar to begin")
    
    # Show welcome info
    st.markdown("""
    ### 🌟 Features
    - **Real-time Emotion Detection**: 7 emotions
    - **Eye Gaze Tracking**: Direction and pupil detection
    - **Blink Rate Monitoring**: Health alerts
    - **Focus Time Tracking**: Productivity insights
    - **Session Analytics**: Comprehensive statistics
    
    ### 🎮 How to Use
    1. Click **Start Monitoring** in sidebar
    2. Allow webcam access
    3. Position your face in the camera
    4. Monitor your health metrics in real-time
    5. Save session data anytime
    """)
