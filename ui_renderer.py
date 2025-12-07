import cv2
import numpy as np

class UIRenderer:
    """Professional UI rendering for the monitoring system"""
    
    def __init__(self, width=1280, height=720):
        self.width = width
        self.height = height
        
    def draw_rounded_rectangle(self, img, pt1, pt2, color, thickness=-1, radius=10):
        """Draw rounded rectangle"""
        x1, y1 = pt1
        x2, y2 = pt2
        
        # Draw rectangles
        cv2.rectangle(img, (x1+radius, y1), (x2-radius, y2), color, thickness)
        cv2.rectangle(img, (x1, y1+radius), (x2, y2-radius), color, thickness)
        
        # Draw circles for corners
        cv2.circle(img, (x1+radius, y1+radius), radius, color, thickness)
        cv2.circle(img, (x2-radius, y1+radius), radius, color, thickness)
        cv2.circle(img, (x1+radius, y2-radius), radius, color, thickness)
        cv2.circle(img, (x2-radius, y2-radius), radius, color, thickness)
    
    def draw_stats_panel(self, frame, stats):
        """Draw main statistics panel"""
        overlay = frame.copy()
        self.draw_rounded_rectangle(overlay, (10, 10), (420, 320), (0, 0, 0), -1, 15)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title
        cv2.putText(frame, "LIVE MONITORING", (25, 45), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        cv2.line(frame, (25, 55), (395, 55), (0, 255, 255), 2)
        
        y = 90
        spacing = 35
        
        # Emotion
        cv2.putText(frame, f"Emotion:", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        cv2.putText(frame, stats.get('emotion', 'Unknown'), (180, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Gaze
        y += spacing
        cv2.putText(frame, f"Gaze:", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        cv2.putText(frame, stats.get('gaze', 'Unknown'), (180, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Blinks
        y += spacing
        cv2.putText(frame, f"Blinks: {stats.get('blinks', 0)}", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Blink rate
        y += spacing
        blink_rate = stats.get('blink_rate', 0)
        color = (0, 255, 0) if blink_rate >= 15 else (0, 165, 255)
        cv2.putText(frame, f"Rate: {blink_rate:.1f}/min", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 1)
        
        # Focus time
        y += spacing
        cv2.putText(frame, f"Focus: {stats.get('focus_time', 0):.1f} min", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Session time
        y += spacing
        cv2.putText(frame, f"Session: {stats.get('session_time', 0):.1f} min", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Stress level
        y += spacing
        stress = stats.get('stress_level', 0)
        stress_color = (0, 255, 0) if stress < 30 else (0, 165, 255) if stress < 60 else (0, 0, 255)
        cv2.putText(frame, f"Stress: {stress:.0f}%", (25, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, stress_color, 1)
        
        return frame
    
    def draw_alert(self, frame, alert):
        """Draw health alert banner"""
        if not alert:
            return frame
        
        h, w = frame.shape[:2]
        
        # Alert color based on severity
        colors = {
            'HIGH': (0, 0, 255),
            'MEDIUM': (0, 165, 255),
            'LOW': (0, 255, 255)
        }
        color = colors.get(alert.get('severity', 'LOW'), (0, 255, 255))
        
        # Draw alert box
        overlay = frame.copy()
        cv2.rectangle(overlay, (w//2-350, 20), (w//2+350, 100), color, -1)
        cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)
        
        # Alert icon
        cv2.circle(frame, (w//2-300, 60), 20, (255, 255, 255), -1)
        cv2.putText(frame, "!", (w//2-310, 75), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
        
        # Alert text
        cv2.putText(frame, "HEALTH ALERT", (w//2-250, 50), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)
        cv2.putText(frame, alert.get('message', ''), (w//2-250, 80), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        return frame
    
    def draw_analytics_panel(self, frame, analytics):
        """Draw analytics panel on the right"""
        h, w = frame.shape[:2]
        
        overlay = frame.copy()
        self.draw_rounded_rectangle(overlay, (w-430, 10), (w-10, 450), (0, 0, 0), -1, 15)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title
        cv2.putText(frame, "ANALYTICS", (w-410, 45), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        cv2.line(frame, (w-410, 55), (w-30, 55), (0, 255, 255), 2)
        
        y = 90
        
        # Emotion distribution
        cv2.putText(frame, "Emotion Distribution:", (w-410, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        y += 30
        
        emotion_stats = analytics.get('emotions', {})
        for emotion, percentage in list(emotion_stats.items())[:5]:
            # Draw bar
            bar_width = int(percentage * 3)
            cv2.rectangle(frame, (w-400, y-15), (w-400+bar_width, y-5), (0, 255, 0), -1)
            
            cv2.putText(frame, f"{emotion}: {percentage:.1f}%", (w-400, y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            y += 30
        
        # Gaze distribution
        y += 20
        cv2.putText(frame, "Gaze Distribution:", (w-410, y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        y += 30
        
        gaze_stats = analytics.get('gaze', {})
        for direction, percentage in list(gaze_stats.items())[:4]:
            bar_width = int(percentage * 3)
            cv2.rectangle(frame, (w-400, y-15), (w-400+bar_width, y-5), (0, 165, 255), -1)
            
            cv2.putText(frame, f"{direction}: {percentage:.1f}%", (w-400, y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            y += 30
        
        return frame
    
    def draw_footer(self, frame):
        """Draw footer with controls"""
        h, w = frame.shape[:2]
        
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, h-50), (w, h), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        cv2.putText(frame, "Q: Quit  |  R: Reset  |  S: Save Session", 
                   (20, h-20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        return frame
