# Quick Guide: Install on Your Phone 📱

Follow these steps to build and install Absurd Breakout on your Android phone via USB.

## Step 1: Prepare Your Phone

### Enable Developer Mode
1. Open **Settings** → **About phone**
2. Tap **Build number** 7 times rapidly
3. You'll see "You are now a developer!"

### Enable USB Debugging
1. Go back to **Settings** → **Developer options** (or **System** → **Developer options**)
2. Turn on **USB debugging**
3. Turn on **Install via USB** (if available)

### Connect Phone
1. Connect your phone to computer with USB cable
2. On your phone, tap **Allow** when asked about USB debugging
3. Select **File Transfer (MTP)** mode if prompted

## Step 2: Install Required Tools

### Install Android SDK & ADB

**Option A: Android Studio (Recommended)**
```bash
# Download from: https://developer.android.com/studio
# Includes everything you need
```

**Option B: Command-line tools**
```bash
sudo apt-get update
sudo apt-get install adb android-sdk
```

### Install Java JDK
```bash
sudo apt-get install openjdk-17-jdk
```

### Verify Installation
```bash
adb version
# Should show: Android Debug Bridge version X.X.X
```

### Check Phone Connection
```bash
adb devices
```
You should see your device listed. If it says "unauthorized", check your phone for the permission prompt.

## Step 3: Build the APK

```bash
cd /home/bryce/projects/breakstuff/android

# Make gradle wrapper executable
chmod +x gradlew

# Build the APK
./gradlew assembleDebug
```

**Wait time:** 2-5 minutes for first build (downloads dependencies)

The APK will be created at:
```
app/build/outputs/apk/debug/app-debug.apk
```

## Step 4: Install on Phone

```bash
# From the android directory:
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

You should see:
```
Performing Streamed Install
Success
```

## Step 5: Launch the Game

### Option 1: Tap the Icon
Look for **"Absurd Breakout"** in your app drawer and tap it.

### Option 2: Launch via ADB
```bash
adb shell am start -n com.absurdbreakout/.MainActivity
```

## 🎮 Game Controls

- **Tap LEFT side** of screen = Move paddle left
- **Tap RIGHT side** of screen = Move paddle right
- **Tap** = Shoot lasers (when power-up is active)
- **Menu buttons** = Tap to select

## ONE-LINE INSTALL (After Setup)

Once you have ADB and tools installed:

```bash
cd /home/bryce/projects/breakstuff/android && ./gradlew assembleDebug && adb install -r app/build/outputs/apk/debug/app-debug.apk && adb shell am start -n com.absurdbreakout/.MainActivity
```

This will build, install, and launch the game in one command!

## Troubleshooting

### "adb: device not found"
```bash
# Reconnect USB cable
# Check phone notification for "USB debugging" permission
# Try: 
adb kill-server
adb start-server
adb devices
```

### "adb: command not found"
```bash
sudo apt-get install adb
# Or install Android Studio which includes adb
```

### "INSTALL_FAILED_UPDATE_INCOMPATIBLE"
```bash
# Uninstall old version first:
adb uninstall com.absurdbreakout
adb install app/build/outputs/apk/debug/app-debug.apk
```

### Gradle build fails
```bash
# Clean and retry:
./gradlew clean
./gradlew assembleDebug
```

### Phone shows "unauthorized"
1. On phone: Settings → Developer options → Revoke USB debugging authorizations
2. Disconnect and reconnect USB
3. Accept the new authorization prompt

## File Locations

- **Android Project:** `/home/bryce/projects/breakstuff/android/`
- **Python Version:** `/home/bryce/projects/breakstuff/python_version/`
- **APK Output:** `android/app/build/outputs/apk/debug/app-debug.apk`

## Next Steps

1. **Play the game!** 🎮
2. **Try different levels** - Use level select menu
3. **Beat all 7 levels** - Progressive difficulty
4. **Modify the code** - Edit Kotlin files in `android/app/src/main/java/`

## Getting Help

- **Detailed guide:** See `android/BUILD_AND_INSTALL.md`
- **Android README:** See `android/README.md`
- **Python version:** See `python_version/README.md`

---

**Ready to break stuff on your phone?** Let's go! 🎮💥📱

