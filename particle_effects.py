import pygame
import random
import math

class Particle:
    def __init__(self, x, y, color, velocity_x=0.0, velocity_y=0.0, lifetime=1.0, size=3.0):
        self.x = float(x)
        self.y = float(y)
        self.color = color
        self.velocity_x = float(velocity_x)
        self.velocity_y = float(velocity_y)
        self.lifetime = float(lifetime)
        self.max_lifetime = float(lifetime)
        self.size = float(size)
        self.alpha = 255
        
    def update(self, delta_time):
        """Update particle position and lifetime"""
        self.x += self.velocity_x * delta_time
        self.y += self.velocity_y * delta_time
        self.lifetime -= delta_time
        
        # Fade out effect
        self.alpha = int(255 * (self.lifetime / self.max_lifetime))
        
        # Gravity effect
        self.velocity_y += 200 * delta_time
        
        return self.lifetime > 0
    
    def draw(self, screen):
        """Draw the particle"""
        if self.lifetime > 0 and self.size > 0:
            color_with_alpha = (*self.color[:3], max(0, min(255, self.alpha)))
            surface = pygame.Surface((int(self.size * 2), int(self.size * 2)), pygame.SRCALPHA)
            pygame.draw.circle(surface, color_with_alpha, 
                             (int(self.size), int(self.size)), int(self.size))
            screen.blit(surface, (int(self.x - self.size), int(self.y - self.size)))


class SparkParticle(Particle):
    def __init__(self, x, y, color, angle, speed):
        velocity_x = math.cos(angle) * speed
        velocity_y = math.sin(angle) * speed
        super().__init__(x, y, color, velocity_x, velocity_y, 
                        lifetime=random.uniform(0.3, 0.8), 
                        size=random.uniform(2, 4))
        self.friction = 0.95
        
    def update(self, delta_time):
        self.velocity_x *= self.friction
        self.velocity_y *= self.friction
        self.velocity_y += 150 * delta_time
        self.x += self.velocity_x * delta_time
        self.y += self.velocity_y * delta_time
        self.lifetime -= delta_time
        self.alpha = int(255 * (self.lifetime / self.max_lifetime))
        self.size *= 0.98
        return self.lifetime > 0 and self.size > 0.5


class TrailParticle(Particle):
    def __init__(self, x, y, color):
        super().__init__(x, y, color, 0, 0, 
                        lifetime=random.uniform(0.2, 0.5), 
                        size=random.uniform(3, 6))
        
    def update(self, delta_time):
        self.lifetime -= delta_time
        self.alpha = int(255 * (self.lifetime / self.max_lifetime))
        self.size *= 0.95
        return self.lifetime > 0 and self.size > 0.5


class CoinCollectionEffect:
    def __init__(self, x, y, color, coin_color):
        self.x = x
        self.y = y
        self.color = color
        self.coin_color = coin_color
        self.progress = 0
        self.finished = False
        self.coin_size = 8
        
    def update(self, delta_time):
        self.progress += delta_time * 5
        if self.progress >= 1.0:
            self.finished = True
        return not self.finished
    
    def draw(self, screen):
        if self.finished:
            return
            
        progress = self.progress
        scale = 1.0 + progress * 3
        alpha = int(255 * (1.0 - progress))
        
        for i in range(3):
            ring_progress = min(1.0, progress * 1.5 - i * 0.2)
            if ring_progress > 0:
                ring_radius = int(self.coin_size * scale * (1 + ring_progress * 2))
                ring_alpha = int(alpha * (1.0 - ring_progress))
                ring_surface = pygame.Surface((ring_radius * 2, ring_radius * 2), pygame.SRCALPHA)
                ring_color = (*self.color[:3], ring_alpha)
                pygame.draw.circle(ring_surface, ring_color, 
                                 (ring_radius, ring_radius), ring_radius, 3)
                screen.blit(ring_surface, 
                          (int(self.x - ring_radius), int(self.y - ring_radius)),
                          special_flags=pygame.BLEND_ALPHA_SDL2)
        
        coin_radius = int(self.coin_size * scale / 2)
        if coin_radius > 0:
            coin_surface = pygame.Surface((coin_radius * 2, coin_radius * 2), pygame.SRCALPHA)
            coin_color = (*self.coin_color[:3], alpha)
            pygame.draw.circle(coin_surface, coin_color, 
                             (coin_radius, coin_radius), coin_radius)
            screen.blit(coin_surface, 
                       (int(self.x - coin_radius), int(self.y - coin_radius)),
                       special_flags=pygame.BLEND_ALPHA_SDL2)
            
            center_radius = int(coin_radius / 2)
            if center_radius > 0:
                center_surface = pygame.Surface((center_radius * 2, center_radius * 2), pygame.SRCALPHA)
                center_color = (255, 255, 0, alpha)
                pygame.draw.circle(center_surface, center_color, 
                                 (center_radius, center_radius), center_radius)
                screen.blit(center_surface, 
                           (int(self.x - center_radius), int(self.y - center_radius)),
                           special_flags=pygame.BLEND_ALPHA_SDL2)


class ParticleSystem:
    def __init__(self):
        self.particles = []
        self.coin_effects = []
        
    def add_particle(self, particle):
        self.particles.append(particle)
        
    def create_explosion(self, x, y, color, count=20):
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(100, 300)
            self.particles.append(SparkParticle(x, y, color, angle, speed))
            
    def create_coin_collect(self, x, y, color, coin_color):
        for _ in range(15):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 200)
            self.particles.append(SparkParticle(x, y, color, angle, speed))
        self.coin_effects.append(CoinCollectionEffect(x, y, color, coin_color))
            
    def create_trail(self, x, y, color):
        if random.random() < 0.3:
            offset_x = random.uniform(-5, 5)
            offset_y = random.uniform(-5, 5)
            self.particles.append(TrailParticle(x + offset_x, y + offset_y, color))
            
    def create_goal_pulse(self, x, y, color):
        if random.random() < 0.1:
            angle = random.uniform(0, 2 * math.pi)
            distance = random.uniform(10, 30)
            px = x + math.cos(angle) * distance
            py = y + math.sin(angle) * distance
            self.particles.append(Particle(px, py, color, 0, -50, 
                                          lifetime=random.uniform(0.5, 1.0),
                                          size=random.uniform(2, 5)))
            
    def update(self, delta_time):
        self.particles = [p for p in self.particles if p.update(delta_time)]
        self.coin_effects = [e for e in self.coin_effects if e.update(delta_time)]
        
    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)
        for effect in self.coin_effects:
            effect.draw(screen)
            
    def clear(self):
        self.particles.clear()
        self.coin_effects.clear()


class Animation:
    def __init__(self, duration):
        self.duration = duration
        self.elapsed = 0
        self.finished = False
        
    def update(self, delta_time):
        self.elapsed += delta_time
        if self.elapsed >= self.duration:
            self.elapsed = self.duration
            self.finished = True
        return not self.finished
    
    def get_progress(self):
        return min(1.0, self.elapsed / self.duration)
    
    def reset(self):
        self.elapsed = 0
        self.finished = False


class FadeAnimation(Animation):
    def __init__(self, duration, fade_in=True):
        super().__init__(duration)
        self.fade_in = fade_in
        
    def get_alpha(self):
        progress = self.get_progress()
        if self.fade_in:
            return int(255 * progress)
        else:
            return int(255 * (1.0 - progress))


class ScaleAnimation(Animation):
    def __init__(self, duration, start_scale=0.0, end_scale=1.0):
        super().__init__(duration)
        self.start_scale = start_scale
        self.end_scale = end_scale
        
    def get_scale(self):
        progress = self.get_progress()
        return self.start_scale + (self.end_scale - self.start_scale) * progress


class PulseAnimation(Animation):
    def __init__(self, duration, min_scale=0.8, max_scale=1.2):
        super().__init__(duration)
        self.min_scale = min_scale
        self.max_scale = max_scale
        
    def update(self, delta_time):
        """Update pulse (loops forever)"""
        self.elapsed += delta_time
        if self.elapsed >= self.duration:
            self.elapsed -= self.duration
        return True
        
    def get_scale(self):
        """Get current scale value"""
        progress = self.get_progress()
        # Use sine wave for smooth pulsing
        sine_value = math.sin(progress * 2 * math.pi)
        scale_range = self.max_scale - self.min_scale
        return self.min_scale + (scale_range / 2) * (1 + sine_value)


class ShakeAnimation(Animation):
    """Screen shake animation"""
    def __init__(self, duration, intensity=10):
        super().__init__(duration)
        self.intensity = intensity
        
    def get_offset(self):
        """Get current shake offset"""
        if self.finished:
            return (0, 0)
        
        # Reduce intensity over time
        current_intensity = self.intensity * (1.0 - self.get_progress())
        offset_x = random.uniform(-current_intensity, current_intensity)
        offset_y = random.uniform(-current_intensity, current_intensity)
        return (int(offset_x), int(offset_y))


class FloatAnimation(Animation):
    """Floating up/down animation"""
    def __init__(self, duration, amplitude=10):
        super().__init__(duration)
        self.amplitude = amplitude
        
    def update(self, delta_time):
        """Update float (loops forever)"""
        self.elapsed += delta_time
        if self.elapsed >= self.duration:
            self.elapsed -= self.duration
        return True
        
    def get_offset_y(self):
        """Get current Y offset"""
        progress = self.get_progress()
        return int(self.amplitude * math.sin(progress * 2 * math.pi))


class AnimationManager:
    """Manages all animations"""
    def __init__(self):
        self.animations = {}
        
    def add_animation(self, name, animation):
        """Add a named animation"""
        self.animations[name] = animation
        
    def get_animation(self, name):
        """Get an animation by name"""
        return self.animations.get(name)
        
    def update(self, delta_time):
        """Update all animations"""
        finished = []
        for name, animation in self.animations.items():
            if not animation.update(delta_time):
                finished.append(name)
        
        # Remove finished one-shot animations
        for name in finished:
            if not isinstance(self.animations[name], (PulseAnimation, FloatAnimation)):
                del self.animations[name]
                
    def clear(self):
        """Clear all animations"""
        self.animations.clear()
