# ABSURD BREAKOUT - Maximum Chaos Edition 🎮💥

A completely over-the-top, chaos-filled Breakout game with EVERYTHING cranked to 11! Built with Pygame. Features a progressive level system where each level introduces new mechanics and chaos!

**Now in portrait mode - designed for a phone-like experience!** 📱

## 🌟 Features

### Mobile-Friendly Design
- **600x1000 portrait screen** - Perfect for vertical gameplay!
- **80 bricks per level** (10 rows × 8 columns) - Optimized for narrower screen
- **Touch-like menu system** - Click to navigate menus
- **7 Unique Levels** - Each with different mechanics and challenges

### 🎮 Menu System
- **Main Menu** - Start game or select specific level
- **Level Select** - Jump to any of the 7 levels directly
- **Easy Navigation** - ESC to return to menu anytime

### 🎯 Level Progression

**Level 1: Warm Up**
- Just normal bricks and power-ups
- Learn the basics!

**Level 2: Getting Spicy**
- Normal + Explosive bricks
- Watch those chain reactions!

**Level 3: Portal Party**
- Normal + Armored bricks
- Portals teleport your ball across the screen!

**Level 4: Moving Madness**
- Normal + Moving + Explosive bricks
- Gravity zones push balls around
- Those bricks won't stay still!

**Level 5: Boss Battle**
- Normal + Armored + Boss bricks
- Boss bricks are 3x wider with 10 HP!
- Portals are back

**Level 6: Chaos Realm**
- Normal + Explosive + Moving + Regenerating bricks
- Gravity zones everywhere
- Random chaos events start happening!

**Level 7: ABSOLUTE MADNESS**
- ALL brick types at once
- Portals + Gravity zones
- Random chaos events
- Pure insanity!

### 🧱 Brick Types
1. **Normal Bricks** - Standard one-hit bricks in rainbow colors
2. **Armored Bricks** (Gray) - Take 3 hits to destroy, show health bar
3. **Explosive Bricks** (Red) - Destroy nearby bricks in a blast radius!
4. **Moving Bricks** (Purple) - They move back and forth because why not
5. **Regenerating Bricks** (Green) - Come back to life after being destroyed
6. **Boss Bricks** (Dark Red) - 3x wider with 10 health, epic battles!

### 🎁 Power-Ups (40% drop chance)
- **[M] Multiball** (Cyan) - Spawns 2 additional balls
- **[B] Big Paddle** (Green) - Increases paddle size
- **[S] Small Paddle** (Orange) - Decreases paddle size (curse!)
- **[T] Slow Motion** (Purple) - Slows down time
- **[L] Laser** (Red) - Shoot lasers with SPACE to destroy bricks
- **[E] Explosive Balls** (Dark Red) - Balls destroy nearby bricks
- **[H] Shield** (Cyan) - Protects ball from falling
- **[M] Magnet** (Magenta) - Ball sticks to paddle
- **[F] Speed Up** (Yellow) - Makes balls faster (chaos!)

### 🌀 Special Objects
- **Portals** (Levels 3, 5, 7) - Swirling portals that teleport balls across the screen
- **Gravity Zones** (Levels 4, 6, 7) - Blue zones that push balls in different directions
- **Chaos Events** (Levels 6, 7) - Random crazy events!

### 🎨 Visual Effects
- **Particle explosions** - Colorful particles when bricks break
- **Ball trails** - Glowing trails behind balls
- **Screen shake** - When explosions happen
- **Combo system** - Chain brick destructions for higher combos!
- **Animated special objects** - Portals rotate and gravity zones pulse
- **Smooth hover effects** - Interactive menu buttons

### 🎲 Random Chaos Events (Levels 6-7)
Every 5-10 seconds in chaos levels, one of these happens:
- **Gravity Flip** - All balls reverse direction
- **Ball Spawn** - 3 random balls appear
- **Brick Shuffle** - Bricks move randomly
- **Speed Boost** - Everything goes faster

### 🎯 Gameplay Mechanics
- Ball angle changes based on paddle hit position
- Lasers can destroy bricks independently
- Explosive chain reactions
- Multiple balls on screen simultaneously
- Complex collision physics with special objects
- Progressive difficulty through 7 levels
- Level select to jump to any challenge

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🎮 How to Play

```bash
python breakout.py
```

### Main Menu
- **Click "START GAME"** - Begin from Level 1
- **Click "LEVEL SELECT"** - Choose any level to start from
- **ESC** - Quit game

### In-Game Controls

- **Left/Right Arrows** - Move paddle
- **SPACE** - Shoot lasers (when laser power-up is active)
- **ESC** - Return to main menu

### Game Over/Win
- **SPACE** or **Click** - Return to main menu

### Objective

- Beat all 7 levels or challenge yourself at any level!
- Break all the bricks in each level (except regenerating ones which don't count)
- Survive the chaos with 3 lives
- Collect power-ups to gain abilities
- Chain combos for massive points
- Watch out for level-specific mechanics!

## 🎪 Tips for Maximum Chaos

1. **Start simple** - Early levels teach you the mechanics
2. **Use level select** - Practice specific levels to master them
3. **Multiball is your friend** - More balls = more destruction
4. **Explosive bricks** - Stand back when you hit them!
5. **Use portals strategically** - Teleport balls to hard-to-reach areas (Levels 3, 5, 7)
6. **Laser power** - Great for precision strikes on boss bricks
7. **Gravity zones** - Use them to redirect balls (Levels 4, 6, 7)
8. **Watch for random events** - Adapt to the chaos (Levels 6-7)
9. **Combo chains** - Hit bricks rapidly for bonus points
10. **Boss bricks** - Focus lasers on them in Level 5
11. **ESC anytime** - Return to menu if you need a break
12. **Final level** - Everything happens at once, stay alert!

## 🏆 Scoring

- Normal brick: **10 points**
- Laser hit: **5 points**
- Explosion splash damage: **5 points**
- Combo multiplier: **Keep hitting bricks!**

## ⚡ Power-Up Duration

- Shield: ~10 seconds
- Laser: Permanent until game over/level change
- Magnet: ~6 seconds
- Slow Motion: ~5 seconds
- Explosive Balls: ~5 seconds

## 🎨 Visual Indicators

- **Level Name** - Top center during gameplay (Gold text)
- **Combo Counter** - Center screen (Gold text)
- **Active Power-ups** - Bottom left corner
- **Ball Count** - Top right
- **Score & Lives** - Top left
- **Slow Motion** - Warning text when active
- **Level Complete** - Full screen message with auto-advance
- **Button Hover** - Buttons light up when hovering

## 🌈 Brick Color Scheme

Random rainbow colors for normal bricks:
Red, Orange, Yellow, Green, Cyan, Blue, Purple, Pink

Special brick colors indicate their type!

## 🎭 The Journey

This isn't your grandpa's Breakout. Choose your own adventure:
- **Story Mode**: Start from Level 1 and progress through all 7 levels
- **Challenge Mode**: Jump to any level via Level Select

Each level introduces new mechanics to master:
- Explosions 💥
- Teleportation portals 🌀
- Gravity manipulation 🌊
- Moving targets 🎯
- Regenerating enemies 🔄
- Boss battles ⚔️
- Pure chaos 🔥

By Level 7, you'll be juggling balls through portals, dodging gravity zones, dealing with explosive chain reactions, and adapting to random events—all at once!

## 🛠️ Technical Features

- 60 FPS gameplay
- Portrait orientation (600x1000)
- Progressive level system
- Menu system with level select
- Mouse/click interaction
- Particle system for explosions
- Dynamic screen shake
- Time dilation (slow motion)
- Advanced collision detection
- Smooth animations
- Auto level transitions

## 🎓 Game Design Philosophy

Instead of throwing everything at once (which was overwhelming), features are introduced gradually:
- **Main menu** lets you choose your path
- **Level select** lets you practice or jump ahead
- Early levels teach mechanics
- Middle levels combine features
- Final levels test mastery
- Each level has a unique identity
- ESC provides quick exit to menu

---

**Screen Size**: 600×1000 (Portrait)
**Difficulty Curve**: Easy → Medium → Hard → Chaotic → ABSURD!
**Total Bricks Per Level**: 80

Beat all 7 levels if you dare, or master your favorite level! 🎮🔥

Enjoy breaking EVERYTHING! 💥
