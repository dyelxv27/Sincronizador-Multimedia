import pygame
import time
from threading import Thread
import sys

def apply_gradient(text):
    
    colors = [
        "\033[38;5;88m",  
        "\033[38;5;130m", 
        "\033[38;5;94m",  
        "\033[38;5;136m", 
        "\033[38;5;166m", 
        "\033[38;5;202m", 
        "\033[38;5;208m", 
        "\033[38;5;124m", 
        "\033[38;5;88m"   
    ]
    
    gradient_text = ''
    for i, char in enumerate(text):
        color = colors[i % len(colors)]
        gradient_text += color + char
    gradient_text += "\033[0m"  
    return gradient_text

def print_lyrics():
    lines = [
        ("Got the music in you, baby", 0.08),
        ("Tell me why", 0.08),
        ("Got the music in you, baby", 0.08),
        ("Tell me why", 0.08),
        ("You've been locked in here forever", 0.05),
        ("And you just can't say goodbye", 0.09),
        ("Your lips, my lips", 0.09),
        ("Apocalypse", 0.009),
        ("Your lips, my lips", 0.09),
        ("Apocalypse", 0.009)
    ]

    delays = [0.1, 2, 0.3, 2, 
              0.2, 6.6, 
              1.2, 6.4, 1.2, 5]

    for i, (line, char_delay) in enumerate(lines):
        if "Apocalypse" in line:
            line = line.replace("Apocalypse", apply_gradient("Apocalypse"))
        for char in line:
            print(char, end='', flush=True)
            time.sleep(char_delay)
        time.sleep(delays[i])
        print('')

if __name__ == "__main__":
    
    pygame.init()
    pygame.mixer.init()

    
    pygame.mixer.music.set_volume(1.0)  

    
    try:
        pygame.mixer.music.load(r'C:/Users/a_bdi/Downloads/Python/Completa/apocalypse (mp3cut.net).mp3')#Agregar la ruta de la cancion en formato mp3
    except pygame.error as e:
        print(f"No se pudo cargar el archivo: {e}")
        exit()

    
    pygame.mixer.music.play()

    
    song_thread = Thread(target=print_lyrics)
    song_thread.start()

    
    try:
        while pygame.mixer.music.get_busy(): 
            time.sleep(1) 
    except KeyboardInterrupt:
        pygame.mixer.music.stop()

    song_thread.join()
