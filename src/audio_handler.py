import sounddevice as sd
import numpy as np
from scipy import signal
import threading
import queue

class AudioHandler:
    def __init__(self, config):
        self.config = config
        self.sample_rate = config.SAMPLE_RATE
        self.chunk_size = config.CHUNK_SIZE
        self.clap_threshold = config.CLAP_THRESHOLD
        self.audio_queue = queue.Queue()
        self.is_recording = True
        
        # Start audio stream
        self.stream = sd.InputStream(
            callback=self.audio_callback,
            channels=1,
            samplerate=self.sample_rate,
            blocksize=self.chunk_size
        )
        self.stream.start()
        
    def audio_callback(self, indata, frames, time, status):
        """Audio callback function"""
        if self.is_recording:
            self.audio_queue.put(indata.copy())
            
    def detect_clap(self):
        """Detect clap sound in audio stream"""
        try:
            # Get audio data
            audio_data = self.audio_queue.get_nowait()
            
            # Calculate RMS (Root Mean Square) for volume detection
            rms = np.sqrt(np.mean(audio_data**2))
            
            # Apply high-pass filter for clap frequency range
            nyquist = self.sample_rate // 2
            low_freq = 2000 / nyquist  # Clap frequencies are typically above 2kHz
            b, a = signal.butter(4, low_freq, btype='high')
            filtered_audio = signal.filtfilt(b, a, audio_data.flatten())
            
            # Calculate energy in filtered signal
            energy = np.sum(filtered_audio**2)
            
            # Detect sudden energy spike (clap characteristic)
            if energy > self.clap_threshold and rms > 0.01:
                return True
                
        except queue.Empty:
            pass
        except Exception as e:
            print(f"Audio processing error: {e}")
            
        return False
        
    def stop(self):
        """Stop audio recording"""
        self.is_recording = False
        self.stream.stop()
        self.stream.close()
