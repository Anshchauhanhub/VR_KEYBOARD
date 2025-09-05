class Config:
    # Camera settings
    CAMERA_WIDTH = 1280
    CAMERA_HEIGHT = 720
    MIN_DETECTION_CONFIDENCE = 0.7
    MIN_TRACKING_CONFIDENCE = 0.5
    
    # Audio settings
    SAMPLE_RATE = 44100
    CHUNK_SIZE = 1024
    CLAP_THRESHOLD = 0.001  # Adjust based on testing
    
    # Keyboard settings
    KEY_SIZE = 60
    KEY_SPACING = 10
    
    # Gesture settings
    PINCH_THRESHOLD = 30  # pixels
    KEYPRESS_COOLDOWN = 0.5  # seconds
