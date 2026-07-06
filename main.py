import pygame as py
from settings import *

screen = py.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
py.display.set_caption("OSCAR BUTLER GET IN THE CORNER")

running = True
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False


py.display.flip()

py.quit()