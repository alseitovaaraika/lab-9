import pygame
import sys
import math
import datetime

pygame.init()

WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey Clock")
CENTER = (WIDTH // 2, HEIGHT // 2)
clock_bg = pygame.image.load("IMG_1350.png")
clock_bg = pygame.transform.scale(clock_bg, (500, 500))
sec_hand_img = pygame.image.load("IMG_1351.png")
min_hand_img = pygame.image.load("IMG_1352.png")

sec_hand_img = pygame.transform.scale(sec_hand_img, (500,500))
min_hand_img = pygame.transform.scale(min_hand_img, (500,500))

def rotate_center(image, angle, pos):
    rotated_image = pygame.transform.rotate(image, angle)
    new_rect = rotated_image.get_rect(center=pos)
    return rotated_image, new_rect
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    now = datetime.datetime.now()
    seconds = now.second
    minutes = now.minute
    sec_angle = -seconds * 6
    min_angle = -minutes * 6
    screen.fill((255, 255, 255))
    screen.blit(clock_bg, (0, 0))
    sec_rotated, sec_rect = rotate_center(sec_hand_img, sec_angle, CENTER)
    min_rotated, min_rect = rotate_center(min_hand_img, min_angle, CENTER)
    screen.blit(sec_rotated, sec_rect)
    screen.blit(min_rotated, min_rect)

    pygame.display.update()
    clock.tick(1)