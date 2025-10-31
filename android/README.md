# Absurd Breakout - Android Native App 🎮📱

A fully native Android game written in Kotlin with Canvas rendering. Maximum chaos in your pocket!

## Features

- **100% Native Kotlin** - No wrappers, no Python, pure Android
- **Custom Canvas Rendering** - Hand-coded game engine
- **Touch Controls** - Tap left/right sides to move paddle
- **Portrait Mode** - Optimized for phone screens
- **7 Progressive Levels** - From warm-up to absolute madness
- **All Power-Ups** - Multiball, lasers, shields, and more!
- **Special Objects** - Portals, gravity zones, particles
- **Menu System** - Main menu and level select

## Project Structure

```
android/
├── app/
│   ├── src/main/
│   │   ├── java/com/absurdbreakout/
│   │   │   ├── MainActivity.kt          # App entry point
│   │   │   ├── GameView.kt              # Main game engine
│   │   │   └── models/                  # Game objects
│   │   │       ├── Ball.kt
│   │   │       ├── Paddle.kt
│   │   │       ├── Brick.kt
│   │   │       ├── PowerUp.kt
│   │   │       ├── Portal.kt
│   │   │       ├── GravityZone.kt
│   │   │       ├── Laser.kt
│   │   │       ├── Particle.kt
│   │   │       └── Button.kt
│   │   ├── res/                         # Resources
│   │   └── AndroidManifest.xml
│   └── build.gradle
├── build.gradle
├── settings.gradle
└── BUILD_AND_INSTALL.md                 # Detailed installation guide
```

## Quick Start

### Build and Install

```bash
cd /home/bryce/projects/breakstuff/android

# Build APK
./gradlew assembleDebug

# Install on connected device
adb install -r app/build/outputs/apk/debug/app-debug.apk

# Launch
adb shell am start -n com.absurdbreakout/.MainActivity
```

### One-Liner
```bash
./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk && adb shell am start -n com.absurdbreakout/.MainActivity
```

## Requirements

- **Android SDK 24+** (Android 7.0 Nougat or higher)
- **Target SDK 34** (Android 14)
- **Kotlin 1.9.20+**
- **Gradle 8.1.4+**

## Technical Details

### Game Engine
- Custom `GameView` extending `SurfaceView`
- 60 FPS game loop in background thread
- Double-buffered rendering with `Canvas`
- Touch-based input handling

### Architecture
- Model classes for all game objects
- Separation of concerns (update/draw)
- Efficient object pooling for particles
- State machine for menu/game states

### Graphics
- All rendering done with Android Canvas API
- Custom particle system
- Smooth animations at 60 FPS
- Anti-aliased graphics

### Controls
- Touch to move: Tap left = move left, tap right = move right
- Hold to continuously move
- Tap to shoot lasers (when power-up active)

## Levels

1. **Warm Up** - Normal bricks only
2. **Getting Spicy** - Explosive bricks added
3. **Portal Party** - Teleportation portals
4. **Moving Madness** - Moving bricks + gravity zones
5. **Boss Battle** - Boss bricks with 10 HP
6. **Chaos Realm** - Regenerating bricks + random events
7. **ABSOLUTE MADNESS** - Everything at once!

## Power-Ups

- **Multiball** (M) - 3 balls at once
- **Big Paddle** (B) - Larger paddle
- **Small Paddle** (S) - Smaller paddle
- **Slow Motion** (T) - Time dilation
- **Laser** (L) - Shoot bricks
- **Explosive Balls** (E) - Destroy nearby bricks
- **Shield** (H) - Prevent ball loss
- **Magnet** (M) - Ball sticks to paddle
- **Speed Up** (F) - Faster balls

## Brick Types

- **Normal** - One hit, rainbow colors
- **Armored** - 3 hits, shows health bar
- **Explosive** - Chain reactions
- **Moving** - Won't stay still
- **Regenerating** - Comes back to life
- **Boss** - 3× wider, 10 HP

## Special Objects

- **Portals** - Teleport balls with cooldown
- **Gravity Zones** - Push balls in directions
- **Particles** - Visual effects

## Performance

- Optimized for 60 FPS
- Efficient collision detection
- Minimal memory allocations
- Battery-friendly rendering

## Known Issues

None! The game is fully functional. If you find any, please report them.

## Development

### Hot Reload During Development
```bash
# Make changes to Kotlin files, then:
./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk
```

### Debugging
```bash
# View app logs
adb logcat | grep "AndroidRuntime"

# Clear app data
adb shell pm clear com.absurdbreakout
```

## Building Release APK

```bash
# For production release (requires signing):
./gradlew assembleRelease
```

Note: Release builds require keystore configuration in `app/build.gradle`.

## Future Enhancements

Potential additions:
- Sound effects and music
- Vibration feedback
- Save high scores locally
- Different difficulty modes
- More levels
- Custom level editor

## Credits

- Original Python/Pygame version in `python_version/`
- Fully rewritten in Kotlin for native Android
- Canvas-based rendering
- Touch-optimized controls

## License

Free to play, break stuff, and have fun! 🎮

---

**App Package:** com.absurdbreakout  
**Min SDK:** 24 (Android 7.0)  
**Target SDK:** 34 (Android 14)  
**Language:** Kotlin 100%  
**Size:** ~2-3 MB

Enjoy the chaos on your phone! 📱💥

