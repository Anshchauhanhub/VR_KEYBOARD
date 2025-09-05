import cv2
import numpy as np
import math

class GestureDetector:
    def __init__(self, config):
        self.config = config
        self.last_keypress_time = 0
        self.keypress_cooldown = 0.5  # seconds
        
    def calculate_distance(self, point1, point2):
        """Calculate distance between two points"""
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
        
    def detect_keypress(self, landmarks, frame):
        """Detect finger pinch gesture for keypress"""
        if not landmarks:
            return None
            
        current_time = cv2.getTickCount() / cv2.getTickFrequency()
        
        # Check cooldown
        if current_time - self.last_keypress_time < self.keypress_cooldown:
            return None
            
        hand_landmarks = landmarks[0]  # Use first hand
        
        # Get landmark points
        h, w, _ = frame.shape
        landmarks_px = []
        
        for landmark in hand_landmarks.landmark:
            x = int(landmark.x * w)
            y = int(landmark.y * h)
            landmarks_px.append((x, y))
            
        # Index finger tip and thumb tip
        index_tip = landmarks_px[8]
        thumb_tip = landmarks_px[4]
        
        # Index finger MCP (base)
        index_mcp = landmarks_px[5]
        
        # Calculate distance between thumb and index finger
        pinch_distance = self.calculate_distance(thumb_tip, index_tip)
        
        # Draw visual feedback
        cv2.circle(frame, index_tip, 10, (0, 255, 0), -1)
        cv2.circle(frame, thumb_tip, 10, (0, 0, 255), -1)
        cv2.line(frame, thumb_tip, index_tip, (255, 0, 0), 2)
        
        # Detect pinch gesture (fingers close together)
        if pinch_distance < 30:  # Threshold for pinch detection
            # Import here to avoid circular import
            from src.keyboard_ui import VirtualKeyboard
            
            # Create temporary keyboard instance to get key position
            temp_kb = VirtualKeyboard(self.config)
            key = temp_kb.get_key_at_position(index_tip[0], index_tip[1])
            
            if key:
                self.last_keypress_time = current_time
                return key
                
        return None
