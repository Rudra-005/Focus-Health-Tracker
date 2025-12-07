import time
from collections import deque

class HealthMonitor:
    """Advanced health monitoring with multiple alert types"""
    
    def __init__(self, blink_threshold=15):
        self.blink_threshold = blink_threshold
        self.blink_count = 0
        self.start_time = time.time()
        self.blink_timestamps = deque(maxlen=100)
        self.was_blinking = False
        
        # Focus tracking
        self.focus_time = 0
        self.distraction_time = 0
        self.last_focus_check = time.time()
        
        # Emotion tracking
        self.emotion_history = deque(maxlen=100)
        self.stress_indicators = ['Angry', 'Fear', 'Sad']
        
        # Alert management
        self.alerts = []
        self.last_alert_time = 0
        self.alert_cooldown = 30
        
    def update_blink(self, is_blinking):
        """Update blink count and timestamps"""
        current_time = time.time()
        if is_blinking and not self.was_blinking:
            self.blink_count += 1
            self.blink_timestamps.append(current_time)
        self.was_blinking = is_blinking
    
    def get_blink_rate(self):
        """Calculate current blink rate per minute"""
        elapsed_minutes = (time.time() - self.start_time) / 60
        if elapsed_minutes > 0:
            return self.blink_count / elapsed_minutes
        return 0
    
    def get_recent_blink_rate(self, window_seconds=60):
        """Get blink rate for recent time window"""
        current_time = time.time()
        recent_blinks = [t for t in self.blink_timestamps 
                        if current_time - t <= window_seconds]
        return len(recent_blinks)
    
    def update_focus(self, is_focused):
        """Track focus vs distraction time"""
        current_time = time.time()
        elapsed = current_time - self.last_focus_check
        
        if is_focused:
            self.focus_time += elapsed
        else:
            self.distraction_time += elapsed
        
        self.last_focus_check = current_time
    
    def add_emotion(self, emotion):
        """Track emotion history"""
        self.emotion_history.append({
            'emotion': emotion,
            'timestamp': time.time()
        })
    
    def get_stress_level(self):
        """Calculate stress level based on recent emotions"""
        if len(self.emotion_history) < 10:
            return 0
        
        recent_emotions = list(self.emotion_history)[-20:]
        stress_count = sum(1 for e in recent_emotions 
                          if e['emotion'] in self.stress_indicators)
        return (stress_count / len(recent_emotions)) * 100
    
    def check_health_alerts(self):
        """Check for various health alerts"""
        current_time = time.time()
        elapsed_minutes = (current_time - self.start_time) / 60
        
        # Cooldown check
        if current_time - self.last_alert_time < self.alert_cooldown:
            return None
        
        # Low blink rate alert
        if elapsed_minutes >= 1:
            blink_rate = self.get_blink_rate()
            if blink_rate < self.blink_threshold:
                self.last_alert_time = current_time
                alert = {
                    'type': 'LOW_BLINK_RATE',
                    'severity': 'HIGH',
                    'message': f'Blink rate: {blink_rate:.1f}/min. Take a break!',
                    'timestamp': current_time
                }
                self.alerts.append(alert)
                return alert
        
        # High stress alert
        stress_level = self.get_stress_level()
        if stress_level > 60:
            self.last_alert_time = current_time
            alert = {
                'type': 'HIGH_STRESS',
                'severity': 'MEDIUM',
                'message': f'Stress level: {stress_level:.0f}%. Consider relaxing.',
                'timestamp': current_time
            }
            self.alerts.append(alert)
            return alert
        
        # Extended focus alert (every 20 minutes)
        if self.focus_time > 1200 and self.focus_time % 1200 < 1:
            self.last_alert_time = current_time
            alert = {
                'type': 'EXTENDED_FOCUS',
                'severity': 'LOW',
                'message': 'Take a 20-second break (20-20-20 rule)',
                'timestamp': current_time
            }
            self.alerts.append(alert)
            return alert
        
        return None
    
    def get_statistics(self):
        """Get comprehensive health statistics"""
        elapsed_minutes = (time.time() - self.start_time) / 60
        total_time = self.focus_time + self.distraction_time
        
        return {
            'session_duration': elapsed_minutes,
            'total_blinks': self.blink_count,
            'blink_rate': self.get_blink_rate(),
            'recent_blink_rate': self.get_recent_blink_rate(),
            'focus_time': self.focus_time / 60,
            'focus_percentage': (self.focus_time / total_time * 100) if total_time > 0 else 0,
            'stress_level': self.get_stress_level(),
            'total_alerts': len(self.alerts)
        }
    
    def reset(self):
        """Reset all monitoring data"""
        self.__init__(self.blink_threshold)
