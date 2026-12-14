from pathlib import Path
import pygame

BASE = Path(__file__).parent
SOUND_PATH = Path(__file__).parent / "assets" / "sounds"

class SoundManager:
    def __init__(self):
        self.sounds = {
            "fail": pygame.mixer.Sound(SOUND_PATH / "Fail.mp3"),
            "eaten": pygame.mixer.Sound(SOUND_PATH / "eaten.mp3"),
            "edible": pygame.mixer.Sound(SOUND_PATH / "edible.mp3"),
            "eaten_pellets": pygame.mixer.Sound(SOUND_PATH / "eaten_pellets.mp3"),
            "normal": pygame.mixer.Sound(SOUND_PATH / "normal.mp3"),
        }

    def play(self, name):
        self.sounds[name].play()
    
    def stop(self,name):
        self.sounds[name].stop()