# renderer.py - Menangani semua rendering grafis 3D dan UI

import pygame
from OpenGL.GL import *
from OpenGL.GLU import *

class Renderer:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        # Definisi warna
        self.COLOR_GROUND = (0.2, 0.7, 0.3)
        self.COLOR_GRID = (0.1, 0.5, 0.2)
        self.COLOR_PLAYER = (1.0, 0.3, 0.3)
        self.COLOR_OBSTACLE = (0.8, 0.2, 0.2)
        self.COLOR_TEXT = (255, 255, 255)
        self.COLOR_GAME_OVER = (255, 0, 0)
    
    def draw_cube(self, x, y, z, size, color):
        """Menggambar kubus 3D dengan warna tertentu"""
        glPushMatrix()
        glTranslatef(x, y, z)
        glColor3f(*color)
        
        # Definisi vertices kubus
        vertices = [
            [size, -size, -size], [size, size, -size], 
            [-size, size, -size], [-size, -size, -size],
            [size, -size, size], [size, size, size], 
            [-size, -size, size], [-size, size, size]
        ]
        
        # Definisi edges untuk outline
        edges = [
            (0,1), (1,2), (2,3), (3,0),
            (4,5), (5,7), (7,6), (6,4),
            (0,4), (1,5), (2,7), (3,6)
        ]
        
        # Definisi faces
        faces = [
            (0,1,2,3), (3,2,7,6), (6,7,5,4),
            (4,5,1,0), (1,5,7,2), (4,0,3,6)
        ]
        
        # Gambar faces
        glBegin(GL_QUADS)
        for face in faces:
            for vertex in face:
                glVertex3fv(vertices[vertex])
        glEnd()
        
        # Gambar outline hitam
        glColor3f(0, 0, 0)
        glLineWidth(2)
        glBegin(GL_LINES)
        for edge in edges:
            for vertex in edge:
                glVertex3fv(vertices[vertex])
        glEnd()
        
        glPopMatrix()
    
    def draw_ground(self, offset):
        """Menggambar ground dengan grid pattern"""
        # Gambar ground plane
        glColor3f(*self.COLOR_GROUND)
        glBegin(GL_QUADS)
        glVertex3f(-10, -1.5, 10)
        glVertex3f(10, -1.5, 10)
        glVertex3f(10, -1.5, -50)
        glVertex3f(-10, -1.5, -50)
        glEnd()
        
        # Gambar grid lines untuk efek visual
        glColor3f(*self.COLOR_GRID)
        glLineWidth(1)
        glBegin(GL_LINES)
        
        # Lines horizontal
        for i in range(-10, 51, 2):
            glVertex3f(-10, -1.49, -i + offset % 2)
            glVertex3f(10, -1.49, -i + offset % 2)
        
        # Lines vertikal
        for i in range(-10, 11, 2):
            glVertex3f(i, -1.49, 10)
            glVertex3f(i, -1.49, -50)
        
        glEnd()
        
        # Gambar garis pembatas jalur
        glColor3f(1, 1, 0)
        glLineWidth(3)
        glBegin(GL_LINES)
        # Garis kiri
        glVertex3f(-1, -1.48, 10)
        glVertex3f(-1, -1.48, -50)
        # Garis kanan
        glVertex3f(1, -1.48, 10)
        glVertex3f(1, -1.48, -50)
        glEnd()
    
    def draw_player(self, x, z):
        """Menggambar pemain (kubus merah)"""
        self.draw_cube(x, -0.5, z, 0.5, self.COLOR_PLAYER)
    
    def draw_obstacles(self, obstacles):
        """Menggambar semua rintangan aktif"""
        for obs in obstacles:
            if obs['active']:
                self.draw_cube(obs['x'], -0.5, obs['z'], 0.5, self.COLOR_OBSTACLE)
    
    def draw_ui(self, score, game_over):
        """Menggambar UI (skor dan teks game over)"""
        # Switch ke mode 2D untuk UI
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        glOrtho(0, self.width, 0, self.height, -1, 1)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()
        
        glDisable(GL_DEPTH_TEST)
        
        # Render skor
        font = pygame.font.Font(None, 48)
        score_text = f'Score: {score}'
        text_surface = font.render(score_text, True, self.COLOR_TEXT)
        text_data = pygame.image.tostring(text_surface, "RGBA", True)
        
        glRasterPos2f(20, self.height - 50)
        glDrawPixels(text_surface.get_width(), text_surface.get_height(), 
                     GL_RGBA, GL_UNSIGNED_BYTE, text_data)
        
        # Render instruksi kontrol
        small_font = pygame.font.Font(None, 28)
        control_text = 'Arrow Keys: Move | R: Restart'
        control_surface = small_font.render(control_text, True, self.COLOR_TEXT)
        control_data = pygame.image.tostring(control_surface, "RGBA", True)
        
        glRasterPos2f(20, 30)
        glDrawPixels(control_surface.get_width(), control_surface.get_height(), 
                     GL_RGBA, GL_UNSIGNED_BYTE, control_data)
        
        # Render game over text
        if game_over:
            game_over_font = pygame.font.Font(None, 72)
            game_over_text = 'GAME OVER!'
            go_surface = game_over_font.render(game_over_text, True, self.COLOR_GAME_OVER)
            go_data = pygame.image.tostring(go_surface, "RGBA", True)
            
            x_pos = (self.width - go_surface.get_width()) // 2
            y_pos = self.height // 2 + 50
            
            glRasterPos2f(x_pos, y_pos)
            glDrawPixels(go_surface.get_width(), go_surface.get_height(), 
                         GL_RGBA, GL_UNSIGNED_BYTE, go_data)
            
            # Restart instruction
            restart_text = 'Press R to Restart'
            restart_surface = font.render(restart_text, True, self.COLOR_TEXT)
            restart_data = pygame.image.tostring(restart_surface, "RGBA", True)
            
            x_pos = (self.width - restart_surface.get_width()) // 2
            y_pos = self.height // 2 - 20
            
            glRasterPos2f(x_pos, y_pos)
            glDrawPixels(restart_surface.get_width(), restart_surface.get_height(), 
                         GL_RGBA, GL_UNSIGNED_BYTE, restart_data)
        
        glEnable(GL_DEPTH_TEST)
        
        # Kembali ke mode 3D
        glPopMatrix()
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)