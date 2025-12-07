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
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase, RTCConfiguration
import av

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
if 'current_emotion' not in st.session_state:
    st.session_state.current_emotion = "Unknown"
if 'current_gaze' not in st.session_state:
    st.session_state.current_gaze = "Unknown"

@st.cache_resource
def load_models():
    json_file = open("Face Detection/emotiondetector.json", "r")
    model_json = json_file.read()
    json_file.close()
    emotion_model = model_from_json(model_json)
    emotion_model.load_weights("Face Detection/emotiondetector.h5")
    
    haar_file = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(haar_file)
    
    gaze = GazeTracking()
    
    return emotion_model, face_cascade, gaze

emotion_model, face_cascade, gaze = load_models()
labels = {0: 'Angry', 1: 'Disgust', 2: 'Fear', 3: 'Happy', 4: 'Neutral', 5: 'Sad', 6: 'Surprise'}

def extract_features(image):
    feature = np.array(image)
    feature = feature.reshape(1, 48, 48, 1)
    return feature / 255.0

class VideoProcessor(VideoProcessorBase):
    def __init__(self):
        self.frame_count = 0
    
    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        self.frame_count += 1
        
        # Gaze tracking
        gaze.refresh(img)
        annotated_frame = gaze.annotated_frame()
        
        # Face detection
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        # Emotion detection
        for (x, y, w, h) in faces:
            face_img = gray[y:y+h, x:x+w]
            cv2.rectangle(annotated_frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            face_img = cv2.resize(face_img, (48, 48))
            img_features = extract_features(face_img)
            pred = emotion_model.predict(img_features, verbose=0)
            emotion = labels[pred.argmax()]
            
            if self.frame_count % 10 == 0:
                st.session_state.emotion_history.append(emotion)
                if len(st.session_state.emotion_history) > 100:
                    st.session_state.emotion_history.pop(0)
            
            st.session_state.current_emotion = emotion
            cv2.putText(annotated_frame, emotion, (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        
        # Gaze processing
        if gaze.is_blinking():
            st.session_state.current_gaze = "Blinking"
            if not st.session_state.was_blinking:
                st.session_state.blink_count += 1
            st.session_state.was_blinking = True
        else:
            st.session_state.was_blinking = False
            if gaze.is_right():
                st.session_state.current_gaze = "Right"
            elif gaze.is_left():
                st.session_state.current_gaze = "Left"
            elif gaze.is_center():
                st.session_state.current_gaze = "Center"
            else:
                st.session_state.current_gaze = "Unknown"
        
        if self.frame_count % 30 == 0:
            st.session_state.gaze_history.append(st.session_state.current_gaze)
            if len(st.session_state.gaze_history) > 100:
                st.session_state.gaze_history.pop(0)
        
        return av.VideoFrame.from_ndarray(annotated_frame, format="bgr24")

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

def save_session():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_data = {
        'timestamp': timestamp,
        'blink_count': st.session_state.blink_count,
        'blink_rate': get_blink_rate(),
        'session_duration': (time.time() - st.session_state.start_time) / 60,
        'emotion_distribution': get_emotion_stats(),
        'gaze_distribution': get_gaze_stats()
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
    
    if st.button("🔄 Reset Statistics", use_container_width=True):
        reset_stats()
        st.success("Statistics reset!")
    
    if st.button("💾 Save Session", use_container_width=True):
        filename = save_session()
        st.success(f"Saved to {filename}")
    
    st.divider()
    
    st.header("📊 Settings")
    blink_threshold = st.slider("Blink Rate Threshold", 10, 25, 15)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📹 Live Feed")
    
    RTC_CONFIGURATION = RTCConfiguration({"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]})
    
    webrtc_streamer(
        key="emotion-gaze-tracker",
        video_processor_factory=VideoProcessor,
        rtc_configuration=RTC_CONFIGURATION,
        media_stream_constraints={"video": True, "audio": False}
    )

with col2:
    st.subheader("📈 Live Statistics")
    
    # Create placeholders for metrics
    metric_placeholder = st.empty()
    alert_placeholder = st.empty()
    analytics_placeholder = st.empty()
    
    # Update loop
    while True:
        with metric_placeholder.container():
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Total Blinks", st.session_state.blink_count)
                st.metric("Emotion", st.session_state.current_emotion)
            with col_b:
                blink_rate = get_blink_rate()
                st.metric("Blink Rate", f"{blink_rate:.1f}/min")
                st.metric("Gaze", st.session_state.current_gaze)
            
            elapsed_minutes = (time.time() - st.session_state.start_time) / 60
            st.metric("Session Time", f"{elapsed_minutes:.1f} min")
        
        # Health alert
        with alert_placeholder.container():
            if elapsed_minutes >= 1 and blink_rate < blink_threshold:
                st.markdown(
                    f'<div class="alert-box">⚠️ LOW BLINK RATE: {blink_rate:.1f}/min - TAKE A BREAK!</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<div class="success-box">✅ Blink rate is healthy</div>',
                    unsafe_allow_html=True
                )
        
        # Analytics
        with analytics_placeholder.container():
            st.divider()
            st.subheader("📊 Analytics")
            
            emotion_stats = get_emotion_stats()
            if emotion_stats:
                st.bar_chart(emotion_stats)
            
            gaze_stats = get_gaze_stats()
            if gaze_stats:
                st.bar_chart(gaze_stats)
        
        time.sleep(1)
