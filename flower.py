import numpy as np
import pygame
import math
import sys

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Life of a Flower")
clock = pygame.time.Clock()

# Colors (RGB)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
GREY = (112, 128, 144)
PINK = (255, 105, 180)

# Easing and Interpolation Helpers
def ease(x):
    # Smooth step easing for stem growth
    return 1.0 if x > 1.0 else (x * x * (3 - 2 * x) if x > 0 else 0)

def smooth(life, threshold):
    # Returns a 0.0 to 1.0 value based on how far past a threshold 'life' is
    scale = 0.15  # duration of the transition
    if life < threshold:
        return 0.0
    if life > threshold + scale:
        return 1.0
    return (life - threshold) / scale

def mix(color1, color2, weight):
    # Interpolate between two RGB colors
    w = max(0.0, min(1.0, weight))
    return (
        int(color1[0] * (1 - w) + color2[0] * w),
        int(color1[1] * (1 - w) + color2[1] * w),
        int(color1[2] * (1 - w) + color2[2] * w)
    )

# Generates the stem coordinates
def get_stem(life, t):
    h = ease(life / 0.4) * 400
    if h < 1:
        return np.array([]), np.array([])
    y = np.linspace(0, h, 200)
    # Adds a gentle sway using the time variable 't'
    x = 14 * np.sin(y / 80 + t)
    return x, y

# Container to track falling petals during the wilt phase
falling_petals = []

def draw_flower(screen, life, t):
    # 1. Draw Stem
    x_stem, y_stem = get_stem(life, t)
    cx, cy = WIDTH // 2, HEIGHT - 50  # Base of the stem
    
    if len(y_stem) > 0:
        # Convert analytical coordinates to Pygame screen coordinates
        points = [(int(cx + x), int(cy - y)) for x, y in zip(x_stem, y_stem)]
        if len(points) > 1:
            pygame.draw.lines(screen, GREEN, False, points, 5)
        # The top of the stem becomes our bloom center
        head_x, head_y = points[-1]
    else:
        head_x, head_y = cx, cy

    # 2. Determine Bloom and Wilt States
    droop = smooth(life, 0.70)
    flower_color = mix(PINK, GREY, droop)
    
    # Apply gravity/droop to the flower head center if wilting
    head_y += int(droop * 80)
    
    # 3. Draw/Animate Petals
    # If not wilting yet, generate and draw connected petals
    if droop < 1.0:
        for ring in range(4):
            # Calculate openness of the current petal ring
            open_val = smooth(life, 0.35 + ring * 0.06) * 1.3
            num_petals = ring * 6 + 6
            radius = (ring + 1) * 15 * min(open_val, 1.0)
            
            if radius > 2:
                for i in range(num_petals):
                    angle = (i / num_petals) * 2 * math.pi + (ring * 0.5)
                    # Petal center point using polar mapping
                    px = head_x + radius * math.cos(angle)
                    py = head_y + radius * math.sin(angle)
                    
                    # If heavily wilting, randomly shed petals into the falling system
                    if droop > 0.1 and np.random.rand() < 0.005 * droop:
                        falling_petals.append({'x': px, 'y': py, 'vy': 0.0, 'color': flower_color})
                    else:
                        pygame.draw.circle(screen, flower_color, (int(px), int(py)), int(10 * (1 - droop)))

    # 4. Process and Render Fallen Petals (Wilting Physics)
    gravity = 9.8 * droop * 0.1
    for p in falling_petals:
        p['vy'] += gravity
        p['y'] += p['vy']
        # Stop at the bottom of the screen
        if p['y'] > HEIGHT - 20:
            p['y'] = HEIGHT - 20
        pygame.draw.circle(screen, p['color'], (int(p['x']), int(p['y'])), 8)

# Main Application Loop
life = 0.0
t = 0.0

while True:
    dt = clock.tick(60) / 1000.0  # Delta time in seconds
    life += dt / 15.0             # Loop scales total lifecycle to ~15 seconds
    t += dt * 2.0                 # Sway speed multiplier

    # Event Handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Reset lifecycle seamlessly once completely dead
    if life > 1.5:
        life = 0.0
        falling_petals.clear()

    # Render Frame
    screen.fill(BLACK)
    draw_flower(screen, life, t)
    pygame.display.flip()
