import cv2
import threading
import time
from src.camera_handler import CameraHandler
from src.audio_handler import AudioHandler
from src.keyboard_ui import VirtualKeyboard
from src.gesture_detector import GestureDetector
from config.settings import Config
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, 
                   format='%(asctime)s - %(levelname)s - %(message)s',
                   handlers=[
                       logging.FileHandler('logs/app.log'),
                       logging.StreamHandler()
                   ])

class VirtualKeyboardApp:
    def __init__(self):
        self.config = Config()
        self.camera_handler = CameraHandler(self.config)
        self.audio_handler = AudioHandler(self.config)
        self.virtual_keyboard = VirtualKeyboard(self.config)
        self.gesture_detector = GestureDetector(self.config)
        self.keyboard_active = False
        self.running = True
        
    def start(self):
        """Start the application with all components"""
        logging.info("Starting Virtual Keyboard Application")
        
        # Start audio monitoring in separate thread
        audio_thread = threading.Thread(target=self.monitor_audio)
        audio_thread.daemon = True
        audio_thread.start()
        
        # Start main camera loop
        self.run_camera_loop()
        
    def monitor_audio(self):
        """Monitor audio for clap detection"""
        while self.running:
            if self.audio_handler.detect_clap():
                self.toggle_keyboard()
                time.sleep(0.5)  # Prevent multiple toggles
                
    def toggle_keyboard(self):
        """Toggle virtual keyboard on/off"""
        self.keyboard_active = not self.keyboard_active
        status = "ON" if self.keyboard_active else "OFF"
        logging.info(f"Virtual Keyboard: {status}")
        
    def run_camera_loop(self):
        """Main camera processing loop"""
        while self.running:
            frame = self.camera_handler.get_frame()
            if frame is None:
                continue
                
            # Process hand landmarks
            landmarks = self.camera_handler.process_frame(frame)
            
            if self.keyboard_active and landmarks:
                # Detect gestures and key presses
                key_pressed = self.gesture_detector.detect_keypress(landmarks, frame)
                if key_pressed:
                    self.virtual_keyboard.press_key(key_pressed)
                    
            # Draw keyboard overlay if active
            if self.keyboard_active:
                frame = self.virtual_keyboard.draw_keyboard(frame, landmarks)
                
            # Display frame
            cv2.imshow('Virtual Keyboard', frame)
            
            # Exit on 'q' key
            if cv2.waitKey(1) & 0xFF == ord('q'):
                self.running = False
                break
                
        self.cleanup()
        
    def cleanup(self):
        """Clean up resources"""
        self.camera_handler.release()
        cv2.destroyAllWindows()
        logging.info("Application closed")

if __name__ == "__main__":
    app = VirtualKeyboardApp()
    app.start()
