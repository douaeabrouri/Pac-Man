import pygame

pygame.init()
font = pygame.font.SysFont("test", 30)
text = font.render("test", True, (255, 255, 0))

screen.blit(text, (100, 50))