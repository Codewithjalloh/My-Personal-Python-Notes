"""
Pygame (rectangle demo) — Open a window, draw shapes, and read keyboard input; this file moves a
rectangle with the arrow keys as a minimal interactive loop.
"""

import pygame
import sys

# Pixels to move the rectangle per key press
STEP = 10

# Initialize all pygame modules
pygame.init()

# Window dimensions in pixels
screen_width, screen_height = 800, 600

# Create display surface (window)
screen = pygame.display.set_mode((screen_width, screen_height))

# Window title bar text
pygame.display.set_caption("My first Pygame")

# Rectangle size
rect_width, rect_height = 100, 200
# Center rectangle horizontally and vertically
rect_x = screen_width / 2 - rect_width / 2
rect_y = screen_height / 2 - rect_height / 2
# Named color
rect_color = pygame.Color('lightyellow')

# Main loop: redraw until user quits
while True:
    # Process all events since last frame
    for event in pygame.event.get():
        # print(event)
        # Window close button
        if event.type == pygame.QUIT:
            sys.exit()
        # Key pressed
        if event.type == pygame.KEYDOWN:
            # Move up if not past top edge
            if event.key == pygame.K_UP and rect_y >= STEP:
                rect_y -= STEP
            # Move down if not past bottom edge
            if event.key == pygame.K_DOWN and rect_y <= screen_height - rect_height - STEP:
                rect_y += STEP
            # Move left if not past left edge
            if event.key == pygame.K_LEFT and rect_x >= STEP:
                rect_x -= STEP
            # Move right if not past right edge
            if event.key == pygame.K_RIGHT and rect_x <= screen_width - rect_width - STEP:
                rect_x += STEP

    # Dark blue background RGB
    screen.fill((32, 52, 71))
    # Draw filled rectangle (surface, color, (x, y, w, h))
    pygame.draw.rect(screen, rect_color,
                     (rect_x, rect_y, rect_width, rect_height))
    # Show drawn frame to the user
    pygame.display.update()
