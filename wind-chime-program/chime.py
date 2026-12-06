import time
import os
import pygame
import random

pygame.init()

number = random.randint(30,60)

noise = pygame.mixer.Sound('wind-chime.mp3')

while True:
    noise.play()
    time.sleep(number)
