import pygame
import sys
import random
import math

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 1000
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
PINK = (255, 192, 203)
LIME = (50, 205, 50)
MAGENTA = (255, 0, 255)
DARK_RED = (139, 0, 0)
DARK_GRAY = (64, 64, 64)
GOLD = (255, 215, 0)

# Paddle settings
PADDLE_WIDTH = 120
PADDLE_HEIGHT = 15
PADDLE_SPEED = 10
PADDLE_COLOR = BLUE

# Ball settings
BALL_SIZE = 10
BALL_SPEED_X = 6
BALL_SPEED_Y = -6
BALL_COLOR = WHITE

# Brick settings
BRICK_WIDTH = 60
BRICK_HEIGHT = 20
BRICK_PADDING = 4
BRICK_OFFSET_TOP = 120
BRICK_OFFSET_LEFT = 30
BRICK_ROWS = 10
BRICK_COLS = 8

# Power-up settings
POWERUP_SIZE = 20
POWERUP_SPEED = 3

# Special object settings
PORTAL_RADIUS = 40
GRAVITY_ZONE_RADIUS = 60


class Button:
    def __init__(self, x, y, width, height, text, color, text_color=WHITE):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.hover_color = tuple(min(c + 30, 255) for c in color)
        self.is_hovered = False
        
    def draw(self, screen, font):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, WHITE, self.rect, 3, border_radius=10)
        
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
    def check_hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered
        
    def is_clicked(self, mouse_pos, mouse_click):
        return self.rect.collidepoint(mouse_pos) and mouse_click


class Particle:
    def __init__(self, x, y, color, velocity=None):
        self.x = x
        self.y = y
        self.color = color
        if velocity:
            self.vx, self.vy = velocity
        else:
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 8)
            self.vx = math.cos(angle) * speed
            self.vy = math.sin(angle) * speed
        self.lifetime = random.randint(20, 50)
        self.size = random.randint(2, 6)
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.2  # Gravity
        self.lifetime -= 1
        
    def draw(self, screen):
        if self.lifetime > 0:
            alpha = int(255 * (self.lifetime / 50))
            size = max(1, int(self.size * (self.lifetime / 50)))
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), size)
            
    def is_alive(self):
        return self.lifetime > 0


class Paddle:
    def __init__(self, x, y):
        self.base_width = PADDLE_WIDTH
        self.width = PADDLE_WIDTH
        self.rect = pygame.Rect(x, y, self.width, PADDLE_HEIGHT)
        self.speed = PADDLE_SPEED
        self.has_laser = False
        self.laser_cooldown = 0
        self.has_shield = False
        self.shield_time = 0
        self.magnet_active = False
        self.magnet_time = 0
        
    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed
            
    def update_size(self):
        old_center = self.rect.centerx
        self.rect.width = self.width
        self.rect.centerx = old_center
        
    def shoot_laser(self):
        if self.has_laser and self.laser_cooldown <= 0:
            self.laser_cooldown = 15
            return [Laser(self.rect.centerx - 5, self.rect.top),
                    Laser(self.rect.centerx + 5, self.rect.top)]
        return []
        
    def update(self):
        if self.laser_cooldown > 0:
            self.laser_cooldown -= 1
        if self.shield_time > 0:
            self.shield_time -= 1
            if self.shield_time <= 0:
                self.has_shield = False
        if self.magnet_time > 0:
            self.magnet_time -= 1
            if self.magnet_time <= 0:
                self.magnet_active = False
            
    def draw(self, screen):
        # Draw shield
        if self.has_shield:
            shield_color = (0, 255, 255, 100)
            pygame.draw.ellipse(screen, CYAN, 
                              (self.rect.x - 10, self.rect.y - 10, 
                               self.rect.width + 20, self.rect.height + 20), 3)
        
        # Draw paddle
        color = PADDLE_COLOR
        if self.magnet_active:
            color = MAGENTA
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        
        # Draw laser cannons
        if self.has_laser:
            pygame.draw.rect(screen, RED, (self.rect.left + 10, self.rect.top - 5, 5, 5))
            pygame.draw.rect(screen, RED, (self.rect.right - 15, self.rect.top - 5, 5, 5))


class Laser:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 3, 15)
        self.speed = 12
        
    def update(self):
        self.rect.y -= self.speed
        
    def draw(self, screen):
        pygame.draw.rect(screen, RED, self.rect)
        pygame.draw.rect(screen, YELLOW, (self.rect.x, self.rect.y, 3, 5))


class Ball:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, BALL_SIZE, BALL_SIZE)
        self.speed_x = BALL_SPEED_X
        self.speed_y = BALL_SPEED_Y
        self.active = True
        self.explosive = False
        self.explosive_time = 0
        self.trail = []
        self.portal_cooldown = 0  # Prevent portal loops
        
    def move(self):
        if self.active:
            self.rect.x += self.speed_x
            self.rect.y += self.speed_y
            
            # Add trail
            self.trail.append((self.rect.centerx, self.rect.centery))
            if len(self.trail) > 10:
                self.trail.pop(0)
            
            # Bounce off walls
            if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:
                self.speed_x = -self.speed_x
            if self.rect.top <= 0:
                self.speed_y = -self.speed_y
                
            # Ball falls off bottom
            if self.rect.top >= SCREEN_HEIGHT:
                self.active = False
                
        if self.explosive_time > 0:
            self.explosive_time -= 1
            if self.explosive_time <= 0:
                self.explosive = False
                
        # Decrease portal cooldown
        if self.portal_cooldown > 0:
            self.portal_cooldown -= 1
                
    def bounce_y(self):
        self.speed_y = -self.speed_y
        
    def bounce_x(self):
        self.speed_x = -self.speed_x
        
    def draw(self, screen):
        # Draw trail
        for i, pos in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)))
            size = int(BALL_SIZE * (i / len(self.trail)) / 2)
            if size > 1:
                color = ORANGE if self.explosive else CYAN
                pygame.draw.circle(screen, color, pos, size)
        
        # Draw ball
        color = ORANGE if self.explosive else BALL_COLOR
        pygame.draw.circle(screen, color, self.rect.center, BALL_SIZE // 2)
        if self.explosive:
            pygame.draw.circle(screen, RED, self.rect.center, BALL_SIZE // 2, 2)
        
    def reset(self, x, y):
        self.rect.x = x
        self.rect.y = y
        self.speed_x = BALL_SPEED_X
        self.speed_y = BALL_SPEED_Y
        self.active = True
        self.trail = []
        self.portal_cooldown = 0


class Brick:
    def __init__(self, x, y, brick_type="normal"):
        self.rect = pygame.Rect(x, y, BRICK_WIDTH, BRICK_HEIGHT)
        self.type = brick_type
        self.alive = True
        self.health = 1
        self.max_health = 1
        self.vx = 0
        self.vy = 0
        self.regenerate_timer = 0
        
        if brick_type == "armored":
            self.health = 3
            self.max_health = 3
            self.color = DARK_GRAY
        elif brick_type == "explosive":
            self.color = RED
        elif brick_type == "moving":
            self.color = PURPLE
            self.vx = random.choice([-1, 1])
        elif brick_type == "regenerating":
            self.color = GREEN
            self.regenerate_timer = 180
        elif brick_type == "boss":
            self.health = 10
            self.max_health = 10
            self.color = DARK_RED
            self.rect.width = BRICK_WIDTH * 3
        else:
            colors = [RED, ORANGE, YELLOW, GREEN, CYAN, BLUE, PURPLE, PINK]
            self.color = random.choice(colors)
            
    def hit(self):
        self.health -= 1
        if self.health <= 0:
            self.alive = False
            return True
        return False
        
    def update(self):
        # Moving bricks
        if self.type == "moving" and self.alive:
            self.rect.x += self.vx
            if self.rect.left <= BRICK_OFFSET_LEFT or self.rect.right >= SCREEN_WIDTH - BRICK_OFFSET_LEFT:
                self.vx = -self.vx
                
        # Regenerating bricks
        if self.type == "regenerating" and not self.alive:
            self.regenerate_timer -= 1
            if self.regenerate_timer <= 0:
                self.alive = True
                self.health = 1
                self.regenerate_timer = 180
        
    def draw(self, screen):
        if self.alive:
            # Draw brick with health-based color
            color = self.color
            if self.type == "armored":
                intensity = int(255 * (self.health / self.max_health))
                color = (intensity // 2, intensity // 2, intensity)
            elif self.type == "boss":
                color = (int(139 * (self.health / self.max_health)), 0, 0)
                
            pygame.draw.rect(screen, color, self.rect)
            pygame.draw.rect(screen, WHITE, self.rect, 1)
            
            # Draw health bar for multi-hit bricks
            if self.health > 1:
                bar_width = int((self.rect.width - 4) * (self.health / self.max_health))
                pygame.draw.rect(screen, GREEN, 
                               (self.rect.x + 2, self.rect.y + 2, bar_width, 3))
        elif self.type == "regenerating" and self.regenerate_timer > 0:
            # Ghost brick
            alpha_rect = pygame.Surface((self.rect.width, self.rect.height))
            alpha_rect.set_alpha(50)
            alpha_rect.fill(self.color)
            screen.blit(alpha_rect, self.rect)


class PowerUp:
    def __init__(self, x, y, power_type):
        self.rect = pygame.Rect(x, y, POWERUP_SIZE, POWERUP_SIZE)
        self.type = power_type
        self.speed = POWERUP_SPEED
        self.active = True
        
        # Power-up types and colors
        self.types = {
            "multiball": (CYAN, "M"),
            "bigpaddle": (GREEN, "B"),
            "smallpaddle": (ORANGE, "S"),
            "slowmo": (PURPLE, "T"),
            "laser": (RED, "L"),
            "explosive": (DARK_RED, "E"),
            "shield": (CYAN, "H"),
            "magnet": (MAGENTA, "M"),
            "speedup": (YELLOW, "F")
        }
        
        self.color, self.letter = self.types.get(power_type, (WHITE, "?"))
        
    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.active = False
            
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, POWERUP_SIZE // 2)
        pygame.draw.circle(screen, WHITE, self.rect.center, POWERUP_SIZE // 2, 2)
        font = pygame.font.Font(None, 16)
        text = font.render(self.letter, True, BLACK)
        text_rect = text.get_rect(center=self.rect.center)
        screen.blit(text, text_rect)


class Portal:
    def __init__(self, x, y, partner=None):
        self.x = x
        self.y = y
        self.partner = partner
        self.radius = PORTAL_RADIUS
        self.rotation = 0
        self.color = random.choice([CYAN, MAGENTA, PURPLE, PINK])
        
    def update(self):
        self.rotation += 2
        
    def draw(self, screen):
        # Outer ring
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius, 4)
        # Inner swirl effect
        for i in range(3):
            angle = math.radians(self.rotation + i * 120)
            inner_x = self.x + math.cos(angle) * (self.radius - 15)
            inner_y = self.y + math.sin(angle) * (self.radius - 15)
            pygame.draw.circle(screen, self.color, (int(inner_x), int(inner_y)), 5)
            
    def check_collision(self, ball):
        dist = math.sqrt((ball.rect.centerx - self.x)**2 + (ball.rect.centery - self.y)**2)
        return dist < self.radius


class GravityZone:
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.radius = GRAVITY_ZONE_RADIUS
        self.direction = direction  # "up", "down", "left", "right"
        self.pulse = 0
        
    def update(self):
        self.pulse = (self.pulse + 0.1) % (2 * math.pi)
        
    def draw(self, screen):
        size = self.radius + math.sin(self.pulse) * 5
        color = (100, 100, 255, 100)
        
        # Draw zone
        pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), int(size), 2)
        
        # Draw arrow
        arrow_length = 20
        if self.direction == "up":
            pygame.draw.line(screen, BLUE, (self.x, self.y + 10), (self.x, self.y - 10), 3)
            pygame.draw.polygon(screen, BLUE, [(self.x, self.y - 15), 
                                              (self.x - 5, self.y - 10), 
                                              (self.x + 5, self.y - 10)])
        elif self.direction == "down":
            pygame.draw.line(screen, BLUE, (self.x, self.y - 10), (self.x, self.y + 10), 3)
            pygame.draw.polygon(screen, BLUE, [(self.x, self.y + 15), 
                                              (self.x - 5, self.y + 10), 
                                              (self.x + 5, self.y + 10)])
        elif self.direction == "left":
            pygame.draw.line(screen, BLUE, (self.x + 10, self.y), (self.x - 10, self.y), 3)
            pygame.draw.polygon(screen, BLUE, [(self.x - 15, self.y), 
                                              (self.x - 10, self.y - 5), 
                                              (self.x - 10, self.y + 5)])
        elif self.direction == "right":
            pygame.draw.line(screen, BLUE, (self.x - 10, self.y), (self.x + 10, self.y), 3)
            pygame.draw.polygon(screen, BLUE, [(self.x + 15, self.y), 
                                              (self.x + 10, self.y - 5), 
                                              (self.x + 10, self.y + 5)])
            
    def apply_force(self, ball):
        dx = self.x - ball.rect.centerx
        dy = self.y - ball.rect.centery
        dist = math.sqrt(dx**2 + dy**2)
        
        if dist < self.radius:
            force = 0.5
            if self.direction == "up":
                ball.speed_y -= force
            elif self.direction == "down":
                ball.speed_y += force
            elif self.direction == "left":
                ball.speed_x -= force
            elif self.direction == "right":
                ball.speed_x += force


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("ABSURD BREAKOUT - Maximum Chaos Edition")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Fonts
        self.title_font = pygame.font.Font(None, 72)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.tiny_font = pygame.font.Font(None, 18)
        
        # Game state
        self.state = "menu"  # "menu", "level_select", "playing"
        self.score = 0
        self.lives = 3
        self.level = 1
        
        # Menu buttons
        button_width = 400
        button_height = 80
        button_x = SCREEN_WIDTH // 2 - button_width // 2
        start_y = 400
        
        self.start_button = Button(button_x, start_y, button_width, button_height, 
                                   "START GAME", BLUE)
        self.level_select_button = Button(button_x, start_y + 120, button_width, button_height, 
                                          "LEVEL SELECT", GREEN)
        
        # Level select buttons (3x3 grid for 7 levels + back button)
        self.level_buttons = []
        level_btn_size = 120
        level_btn_padding = 20
        start_x = SCREEN_WIDTH // 2 - (3 * level_btn_size + 2 * level_btn_padding) // 2
        start_y_levels = 250
        
        for i in range(7):
            row = i // 3
            col = i % 3
            x = start_x + col * (level_btn_size + level_btn_padding)
            y = start_y_levels + row * (level_btn_size + level_btn_padding)
            self.level_buttons.append(
                Button(x, y, level_btn_size, level_btn_size, f"Level {i+1}", PURPLE)
            )
        
        self.back_button = Button(SCREEN_WIDTH // 2 - 150, 800, 300, 60, 
                                  "BACK TO MENU", RED)
        
        # Initialize game objects (will be created when game starts)
        self.paddle = None
        self.balls = []
        self.bricks = []
        self.powerups = []
        self.lasers = []
        self.particles = []
        self.portals = []
        self.gravity_zones = []
        
        # Playing state variables
        self.game_over = False
        self.game_won = False
        self.slowmo = False
        self.slowmo_time = 0
        self.screen_shake = 0
        self.chaos_timer = 600
        self.combo = 0
        self.combo_timer = 0
        self.level_complete = False
        self.level_transition_timer = 0
    
    def start_game(self, starting_level=1):
        """Initialize a new game"""
        self.state = "playing"
        self.score = 0
        self.lives = 3
        self.level = starting_level
        self.game_over = False
        self.game_won = False
        self.level_complete = False
        self.combo = 0
        
        # Create game objects
        self.paddle = Paddle(SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2, 
                            SCREEN_HEIGHT - 80)
        self.balls = [Ball(SCREEN_WIDTH // 2 - BALL_SIZE // 2, 
                          SCREEN_HEIGHT // 2)]
        self.bricks = self.create_bricks()
        self.powerups = []
        self.lasers = []
        self.particles = []
        
        # Initialize level features
        self.portals = []
        self.gravity_zones = []
        self.init_level_features()
        
    def create_bricks(self):
        bricks = []
        
        # Level-specific brick type probabilities
        level_config = self.get_level_config()
        
        for row in range(BRICK_ROWS):
            for col in range(BRICK_COLS):
                brick_x = BRICK_OFFSET_LEFT + col * (BRICK_WIDTH + BRICK_PADDING)
                brick_y = BRICK_OFFSET_TOP + row * (BRICK_HEIGHT + BRICK_PADDING)
                
                # Randomly assign brick types based on level
                rand = random.random()
                brick_type = "normal"
                
                if "explosive" in level_config["brick_types"] and rand < 0.05:
                    brick_type = "explosive"
                elif "armored" in level_config["brick_types"] and rand < 0.12:
                    brick_type = "armored"
                elif "moving" in level_config["brick_types"] and rand < 0.18:
                    brick_type = "moving"
                elif "regenerating" in level_config["brick_types"] and rand < 0.22:
                    brick_type = "regenerating"
                elif "boss" in level_config["brick_types"] and rand < 0.25 and col < BRICK_COLS - 2:
                    brick_type = "boss"
                    
                bricks.append(Brick(brick_x, brick_y, brick_type))
        return bricks
    
    def get_level_config(self):
        """Define what features are active in each level"""
        configs = {
            1: {
                "name": "Warm Up",
                "brick_types": ["normal"],
                "powerups": True,
                "has_portals": False,
                "has_gravity": False,
                "chaos_events": False
            },
            2: {
                "name": "Getting Spicy",
                "brick_types": ["normal", "explosive"],
                "powerups": True,
                "has_portals": False,
                "has_gravity": False,
                "chaos_events": False
            },
            3: {
                "name": "Portal Party",
                "brick_types": ["normal", "armored"],
                "powerups": True,
                "has_portals": True,
                "has_gravity": False,
                "chaos_events": False
            },
            4: {
                "name": "Moving Madness",
                "brick_types": ["normal", "moving", "explosive"],
                "powerups": True,
                "has_portals": False,
                "has_gravity": True,
                "chaos_events": False
            },
            5: {
                "name": "Boss Battle",
                "brick_types": ["normal", "armored", "boss"],
                "powerups": True,
                "has_portals": True,
                "has_gravity": False,
                "chaos_events": False
            },
            6: {
                "name": "Chaos Realm",
                "brick_types": ["normal", "explosive", "moving", "regenerating"],
                "powerups": True,
                "has_portals": False,
                "has_gravity": True,
                "chaos_events": True
            },
            7: {
                "name": "ABSOLUTE MADNESS",
                "brick_types": ["normal", "explosive", "armored", "moving", "regenerating", "boss"],
                "powerups": True,
                "has_portals": True,
                "has_gravity": True,
                "chaos_events": True
            }
        }
        
        # Return config for current level, or final level if beyond
        return configs.get(self.level, configs[7])
    
    def init_level_features(self):
        """Initialize special objects based on current level"""
        config = self.get_level_config()
        
        # Clear existing special objects
        self.portals = []
        self.gravity_zones = []
        
        # Add portals if enabled
        if config["has_portals"]:
            self.portals = self.create_portals()
            
        # Add gravity zones if enabled
        if config["has_gravity"]:
            self.gravity_zones = self.create_gravity_zones()
            
        # Update chaos timer based on level
        if config["chaos_events"]:
            self.chaos_timer = random.randint(300, 600)
        else:
            self.chaos_timer = 999999  # Effectively disabled
    
    def create_portals(self):
        portals = []
        # Create portal pairs at different heights to avoid loops
        # Portal pair 1: Left low, Right high
        portal1 = Portal(80, 550)
        portal2 = Portal(SCREEN_WIDTH - 80, 350)
        portal1.partner = portal2
        portal2.partner = portal1
        portals.extend([portal1, portal2])
        
        # Portal pair 2: Left high, Right low
        portal3 = Portal(80, 750)
        portal4 = Portal(SCREEN_WIDTH - 80, 650)
        portal3.partner = portal4
        portal4.partner = portal3
        portals.extend([portal3, portal4])
        
        return portals
    
    def create_gravity_zones(self):
        return [
            GravityZone(150, 500, "right"),
            GravityZone(SCREEN_WIDTH - 150, 500, "left"),
            GravityZone(SCREEN_WIDTH // 2, 300, "down")
        ]
    
    def spawn_powerup(self, x, y):
        if random.random() < 0.4:  # 40% chance
            power_types = ["multiball", "bigpaddle", "smallpaddle", "slowmo", 
                          "laser", "explosive", "shield", "magnet", "speedup"]
            power_type = random.choice(power_types)
            self.powerups.append(PowerUp(x, y, power_type))
            
    def apply_powerup(self, power_type):
        if power_type == "multiball":
            # Create 2 more balls
            for ball in self.balls[:]:  # Copy list to avoid modification during iteration
                if ball.active:
                    new_ball1 = Ball(ball.rect.x, ball.rect.y)
                    new_ball1.speed_x = ball.speed_x + 2
                    new_ball1.speed_y = ball.speed_y
                    new_ball2 = Ball(ball.rect.x, ball.rect.y)
                    new_ball2.speed_x = ball.speed_x - 2
                    new_ball2.speed_y = ball.speed_y
                    self.balls.extend([new_ball1, new_ball2])
                    break
                    
        elif power_type == "bigpaddle":
            self.paddle.width = min(250, self.paddle.width + 60)
            self.paddle.update_size()
            
        elif power_type == "smallpaddle":
            self.paddle.width = max(60, self.paddle.width - 40)
            self.paddle.update_size()
            
        elif power_type == "slowmo":
            self.slowmo = True
            self.slowmo_time = 300
            
        elif power_type == "laser":
            self.paddle.has_laser = True
            
        elif power_type == "explosive":
            for ball in self.balls:
                if ball.active:
                    ball.explosive = True
                    ball.explosive_time = 300
                    
        elif power_type == "shield":
            self.paddle.has_shield = True
            self.paddle.shield_time = 600
            
        elif power_type == "magnet":
            self.paddle.magnet_active = True
            self.paddle.magnet_time = 400
            
        elif power_type == "speedup":
            for ball in self.balls:
                ball.speed_x *= 1.3
                ball.speed_y *= 1.3
    
    def random_chaos_event(self):
        events = [
            "gravity_flip",
            "spawn_balls",
            "brick_shuffle",
            "speed_boost",
            "rainbow_mode"
        ]
        event = random.choice(events)
        
        if event == "gravity_flip":
            # Reverse all ball velocities
            for ball in self.balls:
                ball.speed_y = -ball.speed_y
                
        elif event == "spawn_balls":
            # Spawn 3 random balls
            for _ in range(3):
                x = random.randint(100, SCREEN_WIDTH - 100)
                y = random.randint(100, 300)
                self.balls.append(Ball(x, y))
                
        elif event == "brick_shuffle":
            # Move all bricks randomly
            for brick in self.bricks:
                if brick.alive and brick.type == "normal":
                    brick.rect.x += random.randint(-20, 20)
                    brick.rect.y += random.randint(-10, 10)
                    
        elif event == "speed_boost":
            for ball in self.balls:
                ball.speed_x *= 1.5
                ball.speed_y *= 1.5
                
    def check_collisions(self):
        for ball in self.balls:
            if not ball.active:
                continue
                
            # Ball and paddle collision
            if ball.rect.colliderect(self.paddle.rect) and ball.speed_y > 0:
                if self.paddle.magnet_active:
                    # Stick to paddle
                    ball.rect.bottom = self.paddle.rect.top
                    ball.speed_y = -abs(ball.speed_y)
                else:
                    ball.bounce_y()
                    # Add variation based on hit position
                    hit_pos = (ball.rect.centerx - self.paddle.rect.left) / self.paddle.rect.width
                    ball.speed_x = int((hit_pos - 0.5) * 15)
                    
            # Shield saves ball
            if self.paddle.has_shield and ball.rect.top > SCREEN_HEIGHT - 100 and ball.speed_y > 0:
                ball.bounce_y()
                
            # Ball and brick collision
            for brick in self.bricks:
                if brick.alive and ball.rect.colliderect(brick.rect):
                    hit = brick.hit()
                    
                    if hit:
                        self.score += 10
                        self.combo += 1
                        self.combo_timer = 60
                        
                        # Explosive brick
                        if brick.type == "explosive":
                            self.explode_bricks(brick.rect.centerx, brick.rect.centery)
                            self.screen_shake = 10
                            
                        # Explosive ball
                        if ball.explosive:
                            self.explode_bricks(brick.rect.centerx, brick.rect.centery)
                            self.screen_shake = 8
                            
                        # Spawn powerup
                        self.spawn_powerup(brick.rect.centerx, brick.rect.centery)
                        
                        # Particles
                        for _ in range(10):
                            self.particles.append(Particle(brick.rect.centerx, 
                                                          brick.rect.centery, 
                                                          brick.color))
                    
                    # Determine bounce direction
                    ball_center_y = ball.rect.centery
                    brick_center_y = brick.rect.centery
                    
                    if abs(ball_center_y - brick_center_y) < BRICK_HEIGHT / 2:
                        ball.bounce_x()
                    else:
                        ball.bounce_y()
                    break
                    
            # Portal collisions
            for portal in self.portals:
                if portal.check_collision(ball) and portal.partner and ball.portal_cooldown == 0:
                    ball.rect.centerx = portal.partner.x
                    ball.rect.centery = portal.partner.y
                    
                    # Set cooldown to prevent immediate re-teleport
                    ball.portal_cooldown = 60  # 1 second at 60 FPS
                    
                    # Add slight angle variation to break loops
                    ball.speed_x += random.uniform(-1, 1)
                    ball.speed_y += random.uniform(-0.5, 0.5)
                    
                    # Add some particles
                    for _ in range(20):
                        self.particles.append(Particle(portal.x, portal.y, portal.color))
                    break
                
            # Gravity zone effects
            for zone in self.gravity_zones:
                zone.apply_force(ball)
                
        # Laser and brick collisions
        for laser in self.lasers:
            for brick in self.bricks:
                if brick.alive and laser.rect.colliderect(brick.rect):
                    hit = brick.hit()
                    if hit:
                        self.score += 5
                        self.spawn_powerup(brick.rect.centerx, brick.rect.centery)
                        for _ in range(5):
                            self.particles.append(Particle(brick.rect.centerx, 
                                                          brick.rect.centery, 
                                                          brick.color))
                    laser.active = False
                    break
                    
        # Powerup and paddle collisions
        for powerup in self.powerups:
            if powerup.rect.colliderect(self.paddle.rect):
                self.apply_powerup(powerup.type)
                powerup.active = False
                for _ in range(15):
                    self.particles.append(Particle(powerup.rect.centerx, 
                                                  powerup.rect.centery, 
                                                  powerup.color))
                    
    def explode_bricks(self, x, y):
        explosion_radius = 100
        for brick in self.bricks:
            if brick.alive:
                dist = math.sqrt((brick.rect.centerx - x)**2 + (brick.rect.centery - y)**2)
                if dist < explosion_radius:
                    brick.hit()
                    if not brick.alive:
                        self.score += 5
                        for _ in range(8):
                            self.particles.append(Particle(brick.rect.centerx, 
                                                          brick.rect.centery, 
                                                          ORANGE))
                    
    def check_game_state(self):
        # Remove inactive balls
        active_balls = [ball for ball in self.balls if ball.active]
        
        # Check if all balls fell off
        if len(active_balls) == 0:
            self.lives -= 1
            if self.lives <= 0:
                self.game_over = True
            else:
                self.balls = [Ball(SCREEN_WIDTH // 2 - BALL_SIZE // 2,
                                  SCREEN_HEIGHT // 2)]
        else:
            self.balls = active_balls
                
        # Check if all destructible bricks are destroyed
        destructible_bricks = [b for b in self.bricks 
                              if b.alive and b.type != "regenerating"]
        if len(destructible_bricks) == 0 and not self.level_complete:
            self.level_complete = True
            self.level_transition_timer = 120  # 2 seconds
    
    def next_level(self):
        """Progress to next level"""
        self.level += 1
        
        # Check if game is won (completed all 7 levels)
        if self.level > 7:
            self.game_won = True
            return
            
        # Reset for next level but keep score and lives
        self.balls = [Ball(SCREEN_WIDTH // 2 - BALL_SIZE // 2, 
                          SCREEN_HEIGHT // 2)]
        self.bricks = self.create_bricks()
        self.powerups = []
        self.lasers = []
        
        # Reset paddle
        self.paddle = Paddle(SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2, 
                            SCREEN_HEIGHT - 80)
        
        # Initialize new level features
        self.init_level_features()
        
        self.level_complete = False
        self.level_transition_timer = 0
        self.combo = 0
            
    def update(self):
        # Only update game if in playing state
        if self.state != "playing":
            return
            
        if not self.game_over and not self.game_won:
            # Handle level transition
            if self.level_complete:
                self.level_transition_timer -= 1
                if self.level_transition_timer <= 0:
                    self.next_level()
                return  # Don't update game during transition
            
            keys = pygame.key.get_pressed()
            
            # Shooting lasers
            if keys[pygame.K_SPACE]:
                new_lasers = self.paddle.shoot_laser()
                self.lasers.extend(new_lasers)
            
            # Update time scaling
            time_scale = 0.5 if self.slowmo else 1.0
            
            # Update objects
            self.paddle.move(keys)
            self.paddle.update()
            
            for _ in range(int(time_scale * 1) or 1):
                for ball in self.balls:
                    ball.move()
                    
            for brick in self.bricks:
                brick.update()
                
            for powerup in self.powerups[:]:
                powerup.update()
                if not powerup.active:
                    self.powerups.remove(powerup)
                    
            for laser in self.lasers[:]:
                laser.update()
                if laser.rect.bottom < 0 or not laser.active:
                    self.lasers.remove(laser)
                    
            for particle in self.particles[:]:
                particle.update()
                if not particle.is_alive():
                    self.particles.remove(particle)
                    
            for portal in self.portals:
                portal.update()
                
            for zone in self.gravity_zones:
                zone.update()
                
            self.check_collisions()
            self.check_game_state()
            
            # Slowmo timer
            if self.slowmo_time > 0:
                self.slowmo_time -= 1
                if self.slowmo_time <= 0:
                    self.slowmo = False
                    
            # Screen shake
            if self.screen_shake > 0:
                self.screen_shake -= 1
                
            # Combo timer
            if self.combo_timer > 0:
                self.combo_timer -= 1
                if self.combo_timer <= 0:
                    self.combo = 0
                    
            # Random chaos events (only if enabled for this level)
            config = self.get_level_config()
            if config["chaos_events"]:
                self.chaos_timer -= 1
                if self.chaos_timer <= 0:
                    self.random_chaos_event()
                    self.chaos_timer = random.randint(300, 600)
            
    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == "menu":
            self.draw_menu()
        elif self.state == "level_select":
            self.draw_level_select()
        elif self.state == "playing":
            self.draw_game()
            
        pygame.display.flip()
    
    def draw_menu(self):
        """Draw main menu"""
        # Title
        title_text = self.title_font.render("ABSURD", True, GOLD)
        title_text2 = self.title_font.render("BREAKOUT", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        title_rect2 = title_text2.get_rect(center=(SCREEN_WIDTH // 2, 230))
        self.screen.blit(title_text, title_rect)
        self.screen.blit(title_text2, title_rect2)
        
        # Subtitle
        subtitle_text = self.small_font.render("Maximum Chaos Edition", True, CYAN)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 310))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Buttons
        mouse_pos = pygame.mouse.get_pos()
        self.start_button.check_hover(mouse_pos)
        self.level_select_button.check_hover(mouse_pos)
        
        self.start_button.draw(self.screen, self.font)
        self.level_select_button.draw(self.screen, self.font)
        
        # Instructions
        inst_text = self.tiny_font.render("Arrow Keys to Move | Space to Shoot Lasers", True, WHITE)
        inst_rect = inst_text.get_rect(center=(SCREEN_WIDTH // 2, 750))
        self.screen.blit(inst_text, inst_rect)
    
    def draw_level_select(self):
        """Draw level select menu"""
        # Title
        title_text = self.font.render("SELECT LEVEL", True, GOLD)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title_text, title_rect)
        
        # Subtitle
        subtitle_text = self.tiny_font.render("Choose your chaos level!", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Level buttons
        mouse_pos = pygame.mouse.get_pos()
        for i, button in enumerate(self.level_buttons):
            button.check_hover(mouse_pos)
            button.draw(self.screen, self.small_font)
            
            # Draw level name under each button
            config = {
                1: "Warm Up",
                2: "Getting Spicy",
                3: "Portal Party",
                4: "Moving Madness",
                5: "Boss Battle",
                6: "Chaos Realm",
                7: "ABSOLUTE MADNESS"
            }
            level_name = self.tiny_font.render(config.get(i+1, ""), True, CYAN)
            name_rect = level_name.get_rect(center=(button.rect.centerx, button.rect.bottom + 15))
            self.screen.blit(level_name, name_rect)
        
        # Back button
        self.back_button.check_hover(mouse_pos)
        self.back_button.draw(self.screen, self.small_font)
    
    def draw_game(self):
        """Draw the actual game"""
        # Screen shake offset
        shake_x = random.randint(-self.screen_shake, self.screen_shake) if self.screen_shake > 0 else 0
        shake_y = random.randint(-self.screen_shake, self.screen_shake) if self.screen_shake > 0 else 0
        
        # Draw special objects
        for zone in self.gravity_zones:
            zone.draw(self.screen)
            
        for portal in self.portals:
            portal.draw(self.screen)
        
        # Draw game objects
        if self.paddle:
            self.paddle.draw(self.screen)
        
        for ball in self.balls:
            ball.draw(self.screen)
            
        for brick in self.bricks:
            brick.draw(self.screen)
            
        for powerup in self.powerups:
            powerup.draw(self.screen)
            
        for laser in self.lasers:
            laser.draw(self.screen)
            
        for particle in self.particles:
            particle.draw(self.screen)
            
        # Draw UI
        score_text = self.small_font.render(f"Score: {self.score}", True, WHITE)
        lives_text = self.small_font.render(f"Lives: {self.lives}", True, WHITE)
        balls_text = self.tiny_font.render(f"Balls: {len(self.balls)}", True, CYAN)
        
        # Level info
        config = self.get_level_config()
        level_text = self.small_font.render(f"Level {self.level}: {config['name']}", True, GOLD)
        
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 40))
        self.screen.blit(balls_text, (SCREEN_WIDTH - 100, 10))
        self.screen.blit(level_text, (SCREEN_WIDTH // 2 - 150, 10))
        
        # Combo display
        if self.combo > 1:
            combo_text = self.font.render(f"COMBO x{self.combo}!", True, GOLD)
            combo_rect = combo_text.get_rect(center=(SCREEN_WIDTH // 2, 50))
            self.screen.blit(combo_text, combo_rect)
        
        # Level complete message
        if self.level_complete:
            level_complete_text = self.font.render("LEVEL COMPLETE!", True, GREEN)
            next_level_text = self.small_font.render(f"Advancing to Level {self.level + 1}...", True, WHITE)
            text_rect = level_complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            next_rect = next_level_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(level_complete_text, text_rect)
            self.screen.blit(next_level_text, next_rect)
        
        # Slowmo indicator
        if self.slowmo:
            slowmo_text = self.small_font.render("SLOW MOTION", True, PURPLE)
            self.screen.blit(slowmo_text, (SCREEN_WIDTH // 2 - 70, 10))
            
        # Active power-ups display
        powerup_y = SCREEN_HEIGHT - 40
        if self.paddle.has_laser:
            laser_text = self.tiny_font.render("LASER", True, RED)
            self.screen.blit(laser_text, (10, powerup_y))
            powerup_y -= 20
        if self.paddle.has_shield:
            shield_text = self.tiny_font.render("SHIELD", True, CYAN)
            self.screen.blit(shield_text, (10, powerup_y))
            powerup_y -= 20
        if self.paddle.magnet_active:
            magnet_text = self.tiny_font.render("MAGNET", True, MAGENTA)
            self.screen.blit(magnet_text, (10, powerup_y))
        
        # Draw game over or win message
        if self.game_over:
            game_over_text = self.font.render("GAME OVER!", True, RED)
            restart_text = self.small_font.render("Press SPACE to restart or ESC to quit", True, WHITE)
            final_score = self.small_font.render(f"Final Score: {self.score}", True, GOLD)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
            score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(restart_text, restart_rect)
            self.screen.blit(final_score, score_rect)
            
        elif self.game_won:
            win_text = self.font.render("ABSOLUTE CHAOS VICTORY!", True, GOLD)
            restart_text = self.small_font.render("Press SPACE to restart or ESC to quit", True, WHITE)
            final_score = self.small_font.render(f"Final Score: {self.score}", True, GOLD)
            text_rect = win_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
            score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
            self.screen.blit(win_text, text_rect)
            self.screen.blit(restart_text, restart_rect)
            self.screen.blit(final_score, score_rect)
        
    def reset_game(self):
        self.score = 0
        self.lives = 3
        self.level = 1
        self.combo = 0
        self.paddle = Paddle(SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2, 
                            SCREEN_HEIGHT - 80)
        self.balls = [Ball(SCREEN_WIDTH // 2 - BALL_SIZE // 2, 
                          SCREEN_HEIGHT // 2)]
        self.bricks = self.create_bricks()
        self.powerups = []
        self.lasers = []
        self.particles = []
        
        # Reset special objects based on level
        self.portals = []
        self.gravity_zones = []
        self.init_level_features()
        
        self.game_over = False
        self.game_won = False
        self.level_complete = False
        self.level_transition_timer = 0
        self.slowmo = False
        self.slowmo_time = 0
        
    def handle_events(self):
        mouse_clicked = False
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_clicked = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # ESC goes back to menu if playing, quits if in menu
                    if self.state == "playing":
                        self.state = "menu"
                    else:
                        self.running = False
                if event.key == pygame.K_SPACE and (self.game_over or self.game_won):
                    self.state = "menu"
        
        # Handle menu clicks
        if self.state == "menu" and mouse_clicked:
            if self.start_button.is_clicked(mouse_pos, True):
                self.start_game(1)
            elif self.level_select_button.is_clicked(mouse_pos, True):
                self.state = "level_select"
                
        # Handle level select clicks
        elif self.state == "level_select" and mouse_clicked:
            if self.back_button.is_clicked(mouse_pos, True):
                self.state = "menu"
            else:
                for i, button in enumerate(self.level_buttons):
                    if button.is_clicked(mouse_pos, True):
                        self.start_game(i + 1)
            
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
