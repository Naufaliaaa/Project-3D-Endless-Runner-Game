# main.py - File utama untuk menjalankan game

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from game_engine import GameEngine
from renderer import Renderer

def main():
    # Inisialisasi Pygame
    pygame.init()
    
    # Ukuran layar
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("3D Endless Runner")
    
    # Setup perspektif OpenGL
    gluPerspective(45, (WIDTH / HEIGHT), 0.1, 50.0)
    glTranslatef(0.0, -2.0, -10)
    glEnable(GL_DEPTH_TEST)
    
    # Inisialisasi game engine dan renderer
    game = GameEngine()
    renderer = Renderer(WIDTH, HEIGHT)
    
    # Main loop
    clock = pygame.time.Clock()
    running = True
    
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game.game_over:
                    game.reset()
        
        # Update game logic
        if not game.game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                game.move_player(-1)
            if keys[pygame.K_RIGHT]:
                game.move_player(1)
            
            game.update()
        
        # Render
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glClearColor(0.5, 0.8, 1.0, 1.0)  # Sky color
        
        glPushMatrix()
        renderer.draw_ground(game.ground_offset)
        renderer.draw_player(game.player_x, game.player_z)
        renderer.draw_obstacles(game.obstacles)
        glPopMatrix()
        
        renderer.draw_ui(game.score, game.game_over)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()