
## Usage

1. **Start the Application**: Run `python main.py`
2. **Activate Keyboard**: Clap your hands to toggle the virtual keyboard
3. **Type**: Make pinch gestures (thumb and index finger together) over keys
4. **Deactivate**: Clap again to turn off the keyboard
5. **Exit**: Press 'q' to quit the application

## Configuration

Adjust settings in `config/settings.py`:
- Camera resolution and detection confidence
- Audio sensitivity and clap threshold
- Keyboard layout and key sizes
- Gesture detection parameters

## Troubleshooting

- **Camera not detected**: Check camera permissions and connections
- **Audio not working**: Verify microphone access and adjust threshold
- **Poor gesture detection**: Ensure good lighting and camera positioning
- **False clap detection**: Adjust `CLAP_THRESHOLD` in settings

## Requirements

- Python 3.10
- Webcam
- Microphone
- Good lighting conditions
