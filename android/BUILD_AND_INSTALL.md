# Android Build and Installation Guide

This guide will help you build and install the Absurd Breakout Android app on your phone via USB.

## Prerequisites

### 1. Install Android SDK and Build Tools

```bash
# On Ubuntu/Debian
sudo apt-get update
sudo apt-get install android-sdk adb

# Or download Android Studio from https://developer.android.com/studio
# Android Studio includes SDK, build tools, and ADB
```

### 2. Install Java JDK 17+

```bash
sudo apt-get install openjdk-17-jdk

# Verify installation
java -version
```

### 3. Set Environment Variables

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/platform-tools
export PATH=$PATH:$ANDROID_HOME/cmdline-tools/latest/bin
```

Then reload:
```bash
source ~/.bashrc
```

### 4. Verify ADB Installation

```bash
adb version
# Should show: Android Debug Bridge version X.X.X
```

## Prepare Your Phone

### 1. Enable Developer Options
1. Go to **Settings** → **About phone**
2. Tap **Build number** 7 times
3. You'll see "You are now a developer!"

### 2. Enable USB Debugging
1. Go to **Settings** → **Developer options**
2. Enable **USB debugging**
3. Enable **Install via USB** (if available)

### 3. Connect Phone
1. Connect your phone via USB cable
2. On your phone, allow USB debugging when prompted
3. Select **File Transfer** or **MTP** mode

### 4. Verify Connection
```bash
adb devices
```

You should see:
```
List of devices attached
<device-id>    device
```

If you see "unauthorized", check your phone for the authorization prompt.

## Build the APK

### Option 1: Using Gradle Wrapper (Recommended)

1. Navigate to the android directory:
```bash
cd /home/bryce/projects/breakstuff/android
```

2. Make gradle wrapper executable:
```bash
chmod +x gradlew
```

3. Build the debug APK:
```bash
./gradlew assembleDebug
```

The APK will be created at:
```
app/build/outputs/apk/debug/app-debug.apk
```

### Option 2: Using Android Studio

1. Open Android Studio
2. Select **Open an Existing Project**
3. Navigate to `/home/bryce/projects/breakstuff/android`
4. Wait for Gradle sync to complete
5. Click **Build** → **Build Bundle(s) / APK(s)** → **Build APK(s)**

## Install on Phone

### Method 1: Direct ADB Install

```bash
cd /home/bryce/projects/breakstuff/android
adb install app/build/outputs/apk/debug/app-debug.apk
```

If the app is already installed, use:
```bash
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

### Method 2: One-Line Build and Install

```bash
cd /home/bryce/projects/breakstuff/android && ./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk
```

## Launch the App

### Option 1: Tap the Icon
Look for "Absurd Breakout" in your app drawer and tap it.

### Option 2: Launch via ADB

```bash
adb shell am start -n com.absurdbreakout/.MainActivity
```

## Troubleshooting

### "adb: command not found"
Install platform-tools:
```bash
sudo apt-get install android-tools-adb android-tools-fastboot
```

### "device unauthorized"
1. Revoke USB debugging authorizations on your phone
2. Disable and re-enable USB debugging
3. Reconnect USB cable
4. Accept the authorization prompt

### "no devices/emulators found"
```bash
# Check USB connection
lsusb

# Restart ADB server
adb kill-server
adb start-server

# Try different USB cable or port
```

### "INSTALL_FAILED_UPDATE_INCOMPATIBLE"
Uninstall the old version first:
```bash
adb uninstall com.absurdbreakout
adb install app/build/outputs/apk/debug/app-debug.apk
```

### Gradle Build Fails
```bash
# Clean and rebuild
./gradlew clean
./gradlew assembleDebug

# If SDK not found, install required SDK versions:
sdkmanager "platforms;android-34"
sdkmanager "build-tools;34.0.0"
```

## Quick Reference Commands

```bash
# List connected devices
adb devices

# Install APK
adb install -r app/build/outputs/apk/debug/app-debug.apk

# Uninstall app
adb uninstall com.absurdbreakout

# Launch app
adb shell am start -n com.absurdbreakout/.MainActivity

# View logs (useful for debugging)
adb logcat | grep "AndroidRuntime"

# Take screenshot
adb shell screencap -p /sdcard/screenshot.png
adb pull /sdcard/screenshot.png

# Build and install in one command
./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk
```

## Development Workflow

```bash
# Make code changes
# Then rebuild and reinstall:
cd /home/bryce/projects/breakstuff/android
./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk && adb shell am start -n com.absurdbreakout/.MainActivity
```

## Game Controls

- **Tap LEFT side** of screen to move paddle left
- **Tap RIGHT side** of screen to move paddle right
- **Tap** to shoot lasers (when laser power-up is active)
- Game auto-detects touch and adjusts paddle accordingly

## Notes

- The app runs in **portrait mode** only
- Screen will stay on while playing
- No special permissions required
- App size: ~2-3 MB

Enjoy breaking stuff on your phone! 🎮📱💥

