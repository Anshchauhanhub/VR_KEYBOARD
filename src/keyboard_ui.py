import cv2
import numpy as np
import pyautogui

class VirtualKeyboard:
    def __init__(self, config):
        self.config = config
        self.keys = [
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]
        self.key_positions = {}
        self.setup_keyboard_layout()
        
    def setup_keyboard_layout(self):
        """Setup keyboard key positions"""
        key_width = 60
        key_height = 60
        start_x = 50
        start_y = 300
        
        for row_idx, row in enumerate(self.keys):
            for key_idx, key in enumerate(row):
                x = start_x + key_idx * (key_width + 10) + row_idx * 30
                y = start_y + row_idx * (key_height + 10)
                
                self.key_positions[key] = {
                    'x1': x,
                    'y1': y,
                    'x2': x + key_width,
                    'y2': y + key_height,
                    'center': (x + key_width//2, y + key_height//2)
                }
                
    def draw_keyboard(self, frame, landmarks=None):
        """Draw virtual keyboard on frame"""
        # Create semi-transparent overlay
        overlay = frame.copy()
        
        for key, pos in self.key_positions.items():
            # Draw key rectangle
            cv2.rectangle(overlay, 
                         (pos['x1'], pos['y1']), 
                         (pos['x2'], pos['y2']), 
                         (255, 255, 255), -1)
            cv2.rectangle(overlay, 
                         (pos['x1'], pos['y1']), 
                         (pos['x2'], pos['y2']), 
                         (0, 0, 0), 2)
            
            # Draw key text
            cv2.putText(overlay, key, 
                       (pos['x1'] + 20, pos['y1'] + 35), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        
        # Blend overlay with original frame
        alpha = 0.7
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
        
        return frame
        
    def get_key_at_position(self, x, y):
        """Get key at given position"""
        for key, pos in self.key_positions.items():
            if pos['x1'] <= x <= pos['x2'] and pos['y1'] <= y <= pos['y2']:
                return key
        return None
        
    def press_key(self, key):
        """Simulate key press"""
        if key:
            pyautogui.press(key.lower())
            print(f"Key pressed: {key}")
