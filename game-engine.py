# game_engine.py - Logika game dan mekanik gameplay

import random

class GameEngine:
    def __init__(self):
        self.player_x = 0
        self.player_z = 0
        self.speed = 0.1
        self.score = 0
        self.game_over = False
        self.obstacles = []
        self.ground_offset = 0
        self.obstacle_timer = 0
        self.player_lanes = [-2, 0, 2]  # 3 jalur untuk pemain
        self.current_lane = 1  # Mulai di tengah
        
    def move_player(self, direction):
        """Gerakkan pemain ke kiri (-1) atau kanan (1)"""
        if direction == -1 and self.current_lane > 0:
            self.current_lane -= 1
            self.player_x = self.player_lanes[self.current_lane]
        elif direction == 1 and self.current_lane < 2:
            self.current_lane += 1
            self.player_x = self.player_lanes[self.current_lane]
    
    def create_obstacle(self):
        """Membuat rintangan baru di posisi acak"""
        lane = random.randint(0, 2)
        x = self.player_lanes[lane]
        z = -30
        return {'x': x, 'z': z, 'active': True}
    
    def update_obstacles(self):
        """Update posisi semua rintangan dan cek tabrakan"""
        for obs in self.obstacles:
            if obs['active']:
                obs['z'] += self.speed
                
                # Cek tabrakan dengan pemain
                if abs(obs['z'] - self.player_z) < 1.0 and abs(obs['x'] - self.player_x) < 1.0:
                    self.game_over = True
                
                # Hapus rintangan yang sudah lewat dan tambah skor
                if obs['z'] > 5:
                    obs['active'] = False
                    self.score += 10
        
        # Hapus rintangan yang tidak aktif dari list
        self.obstacles = [obs for obs in self.obstacles if obs['active']]
    
    def update(self):
        """Update semua elemen game setiap frame"""
        # Update ground offset untuk efek bergerak
        self.ground_offset += self.speed
        
        # Buat rintangan baru secara periodik
        self.obstacle_timer += 1
        if self.obstacle_timer > 30:  # Setiap 30 frame
            self.obstacles.append(self.create_obstacle())
            self.obstacle_timer = 0
            self.speed += 0.001  # Tingkatkan kecepatan bertahap
        
        # Update rintangan dan cek tabrakan
        self.update_obstacles()
        
        # Tambah skor setiap frame
        self.score += 1
    
    def reset(self):
        """Reset game ke kondisi awal"""
        self.player_x = 0
        self.player_z = 0
        self.speed = 0.1
        self.score = 0
        self.game_over = False
        self.obstacles = []
        self.ground_offset = 0
        self.obstacle_timer = 0
        self.current_lane = 1