import pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("music file path")
pygame.mixer.music.set_volume(0.2)
pygame.mixer.music.play()
while True:
    choice=input("enter choice")
    if choice =="p":
        pygame.mixer.music.pause()
    elif choice=="up":
        pygame.mixer.music.unpause()
    elif choice=="s":
        pygame.mixer.music.stop()
    elif choice=="play":
        pygame.mixer.music.play()
    elif choice=="exit":
        break