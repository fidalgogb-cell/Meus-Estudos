from multiprocessing.resource_sharer import stop

import pygame
pygame.init()
pygame.mixer.music.load('musica.mp3')
pygame.mixer.music.play()
comando = ''
while comando != 'STOP' and pygame.mixer.music.get_busy():
    comando = input('Digite STOP para encerrar: ').strip().upper()
pygame.mixer.music.stop()
