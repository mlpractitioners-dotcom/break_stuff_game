# Absurd Breakout - Maximum Chaos Edition 🎮💥

A complete Breakout game with EVERYTHING cranked to 11! Available in both Python (Pygame) and native Android (Kotlin) versions.

## Project Structure

```
breakstuff/
├── python_version/          # Original Pygame version
│   ├── breakout.py          # Main game file
│   ├── requirements.txt     # Python dependencies
│   └── README.md           # Python game documentation
│
└── android/                 # Native Android version
    ├── app/
    │   └── src/main/
    │       ├── java/com/absurdbreakout/  # Kotlin source code
    │       ├── res/                       # Android resources
    │       └── AndroidManifest.xml
    ├── build.gradle
    ├── settings.gradle
    ├── BUILD_AND_INSTALL.md  # Detailed installation guide
    └── README.md             # Android app documentation
```

## Versions

### 🐍 Python/Pygame Version
- **Location:** `python_version/`
- **Platform:** Desktop (Linux, Windows, Mac)
- **Screen:** 600×1000 portrait
- **Installation:** `pip install -r requirements.txt`
- **Run:** `python breakout.py`

### 📱 Android Native Version
- **Location:** `android/`
- **Platform:** Android 7.0+ (SDK 24+)
- **Language:** 100% Kotlin
- **Rendering:** Native Canvas API
- **Installation:** See `android/BUILD_AND_INSTALL.md`

## Game Features

### 🎯 7 Progressive Levels
1. **Warm Up** - Normal bricks + power-ups
2. **Getting Spicy** - Explosive bricks
3. **Portal Party** - Teleportation portals
4. **Moving Madness** - Moving bricks + gravity zones
5. **Boss Battle** - Boss bricks (10 HP each)
6. **Chaos Realm** - Regenerating bricks + random events
7. **ABSOLUTE MADNESS** - Everything at once!

### 🧱 6 Brick Types
- **Normal** - One-hit, rainbow colors
- **Armored** - 3 hits with health bars
- **Explosive** - Chain reaction AOE damage
- **Moving** - They won't sit still
- **Regenerating** - Come back to life
- **Boss** - 3× wider, 10 HP

### 🎁 9 Power-Ups
- **Multiball** - Spawn extra balls
- **Big/Small Paddle** - Size modifiers
- **Lasers** - Shoot bricks
- **Slow Motion** - Time dilation
- **Explosive Balls** - AOE destruction
- **Shield** - Ball safety net
- **Magnet** - Ball sticks to paddle
- **Speed Up** - Faster balls

### 🌀 Special Objects
- **Portals** - Teleport balls with cooldown system
- **Gravity Zones** - Push balls in different directions
- **Particle Effects** - Colorful explosions

### 🎮 Features
- Menu system with level select
- Touch/keyboard controls
- Combo system
- Screen shake effects
- Ball trails
- Health bars for tough bricks
- Progressive difficulty

## Quick Start

### Python Version

```bash
cd python_version
pip install -r requirements.txt
python breakout.py
```

**Controls:**
- Arrow Keys: Move paddle
- Space: Shoot lasers / Restart
- ESC: Return to menu

### Android Version

```bash
cd android

# Build
./gradlew assembleDebug

# Install on phone via USB
adb install -r app/build/outputs/apk/debug/app-debug.apk

# Launch
adb shell am start -n com.absurdbreakout/.MainActivity
```

**Controls:**
- Tap left/right side to move paddle
- Tap to shoot lasers
- Touch anywhere to navigate menus

## Installation Guides

- **Python:** See `python_version/README.md`
- **Android:** See `android/BUILD_AND_INSTALL.md` (comprehensive guide)

## Android USB Installation Requirements

1. **Enable Developer Options** on your phone
2. **Enable USB Debugging**
3. **Install ADB** on your computer
4. **Connect phone** via USB
5. **Build and install** APK

Full step-by-step instructions in `android/BUILD_AND_INSTALL.md`

## Technical Details

### Python Version
- **Engine:** Pygame 2.5.2
- **Resolution:** 600×1000
- **FPS:** 60
- **Bricks per level:** 80 (10×8)

### Android Version
- **Language:** Kotlin 1.9.20
- **Min SDK:** 24 (Android 7.0)
- **Target SDK:** 34 (Android 14)
- **Rendering:** Android Canvas API
- **Architecture:** Custom game engine with SurfaceView
- **Size:** ~2-3 MB

## Development

### Python
```bash
# Edit breakout.py and run
python python_version/breakout.py
```

### Android
```bash
# Edit Kotlin files, then rebuild and reinstall:
cd android
./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk
```

## Game Mechanics

- **Ball Physics:** Angle changes based on paddle hit position
- **Combos:** Chain brick breaks for higher scores
- **Portal Cooldown:** 1-second cooldown prevents infinite loops
- **Explosion Radius:** 200px for explosive bricks
- **Power-Up Drop Rate:** 40%

## Scoring

- Normal brick: **10 points**
- Laser hit: **5 points**
- Explosion damage: **5 points**
- Combos: **Keep the chain going!**

## Level Progression

Beat all 7 levels or use level select to jump to any level. Each level introduces new mechanics:

- Levels 1-2: Basic mechanics
- Levels 3-5: Special objects introduced
- Levels 6-7: Full chaos mode

## Both Versions Feature

✅ All 7 levels  
✅ All brick types  
✅ All power-ups  
✅ Portals with cooldown  
✅ Gravity zones  
✅ Particle effects  
✅ Menu system  
✅ Level select  
✅ Touch/keyboard controls  
✅ 60 FPS gameplay  

## Why Two Versions?

- **Python:** Quick to develop, easy to modify, desktop-focused
- **Android:** Native performance, mobile-optimized, no dependencies

Both versions have feature parity!

## Future Enhancements

Potential additions:
- Sound effects and music
- Haptic feedback (Android)
- Online leaderboards
- Custom level editor
- More power-ups
- Boss battles
- Achievements

## Troubleshooting

### Python
- **pygame not found:** Run `pip install -r python_version/requirements.txt`
- **Display issues:** Check screen resolution settings

### Android
- **adb not found:** Install Android platform-tools
- **device unauthorized:** Accept USB debugging prompt on phone
- **Build fails:** Install Android SDK 34 and build-tools

See `android/BUILD_AND_INSTALL.md` for detailed troubleshooting.

## Credits

- Game Design: Classic Breakout with modern chaos
- Python Version: Pygame engine
- Android Version: Native Kotlin with Canvas rendering
- All code written from scratch

## License

Free to play, modify, and share! Break stuff and have fun! 🎮💥

---

**Choose your platform and start breaking bricks!** 🎯

- Desktop? → `python_version/`
- Android Phone? → `android/`

Both versions deliver maximum chaos! 🔥
