package com.absurdbreakout

import android.content.Context
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import android.view.MotionEvent
import android.view.SurfaceHolder
import android.view.SurfaceView
import com.absurdbreakout.models.*
import kotlin.random.Random

class GameView(context: Context) : SurfaceView(context), SurfaceHolder.Callback {
    
    private val gameThread: GameThread
    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    
    // Game state
    private var state = GameState.MENU
    private var score = 0
    private var lives = 3
    private var level = 1
    private var combo = 0
    private var comboTimer = 0
    private var gameOver = false
    private var gameWon = false
    private var levelComplete = false
    private var levelTransitionTimer = 0
    
    // Game objects
    private var paddle: Paddle? = null
    private val balls = mutableListOf<Ball>()
    private val bricks = mutableListOf<Brick>()
    private val powerups = mutableListOf<PowerUp>()
    private val lasers = mutableListOf<Laser>()
    private val particles = mutableListOf<Particle>()
    private val portals = mutableListOf<Portal>()
    private val gravityZones = mutableListOf<GravityZone>()
    
    // Menu buttons
    private lateinit var startButton: Button
    private lateinit var levelSelectButton: Button
    private lateinit var backButton: Button
    private val levelButtons = mutableListOf<Button>()
    
    // Screen shake
    private var screenShake = 0
    
    init {
        holder.addCallback(this)
        gameThread = GameThread(holder, this)
        isFocusable = true
    }
    
    override fun surfaceCreated(holder: SurfaceHolder) {
        createMenuButtons()
        gameThread.setRunning(true)
        gameThread.start()
    }
    
    override fun surfaceChanged(holder: SurfaceHolder, format: Int, width: Int, height: Int) {}
    
    override fun surfaceDestroyed(holder: SurfaceHolder) {
        var retry = true
        gameThread.setRunning(false)
        while (retry) {
            try {
                gameThread.join()
                retry = false
            } catch (e: InterruptedException) {
                e.printStackTrace()
            }
        }
    }
    
    private fun createMenuButtons() {
        val buttonWidth = 800f
        val buttonHeight = 160f
        val buttonX = width / 2f - buttonWidth / 2
        
        startButton = Button(buttonX, 800f, buttonWidth, buttonHeight, "START GAME", Color.BLUE)
        levelSelectButton = Button(buttonX, 1000f, buttonWidth, buttonHeight, "LEVEL SELECT", Color.GREEN)
        
        // Level select buttons
        val levelBtnSize = 240f
        val padding = 40f
        val startX = width / 2f - (3 * levelBtnSize + 2 * padding) / 2
        val startY = 500f
        
        for (i in 0 until 7) {
            val row = i / 3
            val col = i % 3
            val x = startX + col * (levelBtnSize + padding)
            val y = startY + row * (levelBtnSize + padding)
            levelButtons.add(Button(x, y, levelBtnSize, levelBtnSize, "Level ${i + 1}", Color.MAGENTA))
        }
        
        backButton = Button(width / 2f - 300, 1600f, 600f, 120f, "BACK TO MENU", Color.RED)
    }
    
    private fun startGame(startLevel: Int = 1) {
        state = GameState.PLAYING
        score = 0
        lives = 3
        level = startLevel
        gameOver = false
        gameWon = false
        levelComplete = false
        combo = 0
        
        paddle = Paddle(width / 2f - Paddle.BASE_WIDTH / 2, height - 160f, width.toFloat())
        balls.clear()
        balls.add(Ball(width / 2f - Ball.SIZE / 2, height / 2f, width.toFloat(), height.toFloat()))
        
        createBricks()
        powerups.clear()
        lasers.clear()
        particles.clear()
        initLevelFeatures()
    }
    
    private fun createBricks() {
        bricks.clear()
        val config = getLevelConfig()
        val cols = 8
        val rows = 10
        val offsetLeft = 60f
        val offsetTop = 240f
        
        for (row in 0 until rows) {
            for (col in 0 until cols) {
                val x = offsetLeft + col * (Brick.WIDTH + Brick.PADDING)
                val y = offsetTop + row * (Brick.HEIGHT + Brick.PADDING)
                
                val type = when {
                    "explosive" in config.brickTypes && Random.nextFloat() < 0.05f -> BrickType.EXPLOSIVE
                    "armored" in config.brickTypes && Random.nextFloat() < 0.12f -> BrickType.ARMORED
                    "moving" in config.brickTypes && Random.nextFloat() < 0.18f -> BrickType.MOVING
                    "regenerating" in config.brickTypes && Random.nextFloat() < 0.22f -> BrickType.REGENERATING
                    "boss" in config.brickTypes && Random.nextFloat() < 0.25f && col < cols - 2 -> BrickType.BOSS
                    else -> BrickType.NORMAL
                }
                
                bricks.add(Brick(x, y, type))
            }
        }
    }
    
    private fun getLevelConfig(): LevelConfig {
        return when (level) {
            1 -> LevelConfig("Warm Up", listOf("normal"), false, false, false)
            2 -> LevelConfig("Getting Spicy", listOf("normal", "explosive"), false, false, false)
            3 -> LevelConfig("Portal Party", listOf("normal", "armored"), true, false, false)
            4 -> LevelConfig("Moving Madness", listOf("normal", "moving", "explosive"), false, true, false)
            5 -> LevelConfig("Boss Battle", listOf("normal", "armored", "boss"), true, false, false)
            6 -> LevelConfig("Chaos Realm", listOf("normal", "explosive", "moving", "regenerating"), false, true, true)
            7 -> LevelConfig("ABSOLUTE MADNESS", listOf("normal", "explosive", "armored", "moving", "regenerating", "boss"), true, true, true)
            else -> getLevelConfig() // Default to level 7
        }
    }
    
    private fun initLevelFeatures() {
        portals.clear()
        gravityZones.clear()
        
        val config = getLevelConfig()
        
        if (config.hasPortals) {
            createPortals()
        }
        
        if (config.hasGravity) {
            createGravityZones()
        }
    }
    
    private fun createPortals() {
        val portal1 = Portal(160f, 1100f, Color.CYAN)
        val portal2 = Portal(width - 160f, 700f, Color.MAGENTA)
        portal1.partner = portal2
        portal2.partner = portal1
        portals.add(portal1)
        portals.add(portal2)
        
        val portal3 = Portal(160f, 1500f, Color.rgb(128, 0, 128))
        val portal4 = Portal(width - 160f, 1300f, Color.rgb(255, 192, 203))
        portal3.partner = portal4
        portal4.partner = portal3
        portals.add(portal3)
        portals.add(portal4)
    }
    
    private fun createGravityZones() {
        gravityZones.add(GravityZone(300f, 1000f, GravityZone.Direction.RIGHT))
        gravityZones.add(GravityZone(width - 300f, 1000f, GravityZone.Direction.LEFT))
        gravityZones.add(GravityZone(width / 2f, 600f, GravityZone.Direction.DOWN))
    }
    
    fun update() {
        when (state) {
            GameState.MENU, GameState.LEVEL_SELECT -> {
                // No updates needed for menu
            }
            GameState.PLAYING -> updateGame()
        }
    }
    
    private fun updateGame() {
        if (gameOver || gameWon) return
        
        if (levelComplete) {
            levelTransitionTimer--
            if (levelTransitionTimer <= 0) {
                nextLevel()
            }
            return
        }
        
        paddle?.update()
        
        balls.forEach { it.update() }
        bricks.forEach { it.update() }
        powerups.removeAll { powerup ->
            powerup.update()
            !powerup.active
        }
        lasers.removeAll { laser ->
            laser.update()
            !laser.active
        }
        particles.removeAll { particle ->
            particle.update()
            !particle.isAlive()
        }
        portals.forEach { it.update() }
        gravityZones.forEach { it.update() }
        
        checkCollisions()
        checkGameState()
        
        if (screenShake > 0) screenShake--
        if (comboTimer > 0) {
            comboTimer--
            if (comboTimer <= 0) combo = 0
        }
    }
    
    private fun checkCollisions() {
        paddle?.let { pad ->
            balls.forEach { ball ->
                if (!ball.active) return@forEach
                
                // Ball and paddle
                if (RectF.intersects(ball.rect, pad.rect) && ball.speedY > 0) {
                    if (pad.magnetActive) {
                        ball.rect.bottom = pad.rect.top
                        ball.speedY = -kotlin.math.abs(ball.speedY)
                    } else {
                        ball.bounceY()
                        val hitPos = (ball.rect.centerX() - pad.rect.left) / pad.rect.width()
                        ball.speedX = (hitPos - 0.5f) * 30
                    }
                }
                
                // Shield saves ball
                if (pad.hasShield && ball.rect.top > height - 200 && ball.speedY > 0) {
                    ball.bounceY()
                }
                
                // Ball and bricks
                for (brick in bricks) {
                    if (!brick.alive || !RectF.intersects(ball.rect, brick.rect)) continue
                    
                    val hit = brick.hit()
                    if (hit) {
                        score += 10
                        combo++
                        comboTimer = 60
                        
                        if (brick.type == BrickType.EXPLOSIVE || ball.explosive) {
                            explodeBricks(brick.rect.centerX(), brick.rect.centerY())
                            screenShake = 10
                        }
                        
                        spawnPowerUp(brick.rect.centerX(), brick.rect.centerY())
                        
                        for (i in 0 until 10) {
                            particles.add(Particle(brick.rect.centerX(), brick.rect.centerY(), brick.color))
                        }
                    }
                    
                    val ballCenterY = ball.rect.centerY()
                    val brickCenterY = brick.rect.centerY()
                    
                    if (kotlin.math.abs(ballCenterY - brickCenterY) < Brick.HEIGHT / 2) {
                        ball.bounceX()
                    } else {
                        ball.bounceY()
                    }
                    break
                }
                
                // Portals
                for (portal in portals) {
                    if (portal.checkCollision(ball) && portal.partner != null && ball.portalCooldown == 0) {
                        portal.partner?.let { partner ->
                            ball.rect.offsetTo(partner.x - Ball.SIZE / 2, partner.y - Ball.SIZE / 2)
                            ball.portalCooldown = 60
                            ball.speedX += Random.nextFloat() * 2 - 1
                            ball.speedY += Random.nextFloat() - 0.5f
                            
                            for (i in 0 until 20) {
                                particles.add(Particle(portal.x, portal.y, portal.color))
                            }
                        }
                        break
                    }
                }
                
                // Gravity zones
                for (zone in gravityZones) {
                    zone.applyForce(ball)
                }
            }
            
            // Lasers and bricks
            for (laser in lasers) {
                for (brick in bricks) {
                    if (brick.alive && RectF.intersects(laser.rect, brick.rect)) {
                        val hit = brick.hit()
                        if (hit) {
                            score += 5
                            spawnPowerUp(brick.rect.centerX(), brick.rect.centerY())
                            for (i in 0 until 5) {
                                particles.add(Particle(brick.rect.centerX(), brick.rect.centerY(), brick.color))
                            }
                        }
                        laser.active = false
                        break
                    }
                }
            }
            
            // Powerups and paddle
            for (powerup in powerups) {
                if (RectF.intersects(powerup.rect, pad.rect)) {
                    applyPowerUp(powerup.type)
                    powerup.active = false
                    for (i in 0 until 15) {
                        particles.add(Particle(powerup.rect.centerX(), powerup.rect.centerY(), powerup.type.color))
                    }
                }
            }
        }
    }
    
    private fun explodeBricks(x: Float, y: Float) {
        val explosionRadius = 200f
        for (brick in bricks) {
            if (!brick.alive) continue
            val dx = brick.rect.centerX() - x
            val dy = brick.rect.centerY() - y
            val dist = kotlin.math.sqrt(dx * dx + dy * dy)
            if (dist < explosionRadius) {
                brick.hit()
                if (!brick.alive) {
                    score += 5
                    for (i in 0 until 8) {
                        particles.add(Particle(brick.rect.centerX(), brick.rect.centerY(), Color.rgb(255, 165, 0)))
                    }
                }
            }
        }
    }
    
    private fun spawnPowerUp(x: Float, y: Float) {
        if (Random.nextFloat() < 0.4f) {
            val types = PowerUpType.values()
            val type = types[Random.nextInt(types.size)]
            powerups.add(PowerUp(x - PowerUp.SIZE / 2, y, type, height.toFloat()))
        }
    }
    
    private fun applyPowerUp(type: PowerUpType) {
        paddle?.let { pad ->
            when (type) {
                PowerUpType.MULTIBALL -> {
                    balls.firstOrNull { it.active }?.let { ball ->
                        balls.add(Ball(ball.rect.left, ball.rect.top, width.toFloat(), height.toFloat()).apply {
                            speedX = ball.speedX + 4
                            speedY = ball.speedY
                        })
                        balls.add(Ball(ball.rect.left, ball.rect.top, width.toFloat(), height.toFloat()).apply {
                            speedX = ball.speedX - 4
                            speedY = ball.speedY
                        })
                    }
                }
                PowerUpType.BIG_PADDLE -> {
                    pad.width = minOf(500f, pad.width + 120)
                }
                PowerUpType.SMALL_PADDLE -> {
                    pad.width = maxOf(120f, pad.width - 80)
                }
                PowerUpType.LASER -> pad.hasLaser = true
                PowerUpType.EXPLOSIVE -> {
                    balls.forEach {
                        if (it.active) {
                            it.explosive = true
                            it.explosiveTime = 300
                        }
                    }
                }
                PowerUpType.SHIELD -> {
                    pad.hasShield = true
                    pad.shieldTime = 600
                }
                PowerUpType.MAGNET -> {
                    pad.magnetActive = true
                    pad.magnetTime = 400
                }
                PowerUpType.SPEED_UP -> {
                    balls.forEach {
                        it.speedX *= 1.3f
                        it.speedY *= 1.3f
                    }
                }
                else -> {}
            }
        }
    }
    
    private fun checkGameState() {
        val activeBalls = balls.filter { it.active }
        
        if (activeBalls.isEmpty()) {
            lives--
            if (lives <= 0) {
                gameOver = true
            } else {
                balls.clear()
                balls.add(Ball(width / 2f - Ball.SIZE / 2, height / 2f, width.toFloat(), height.toFloat()))
            }
        }
        
        val destructibleBricks = bricks.filter { it.alive && it.type != BrickType.REGENERATING }
        if (destructibleBricks.isEmpty() && !levelComplete) {
            levelComplete = true
            levelTransitionTimer = 120
        }
    }
    
    private fun nextLevel() {
        level++
        if (level > 7) {
            gameWon = true
            return
        }
        
        balls.clear()
        balls.add(Ball(width / 2f - Ball.SIZE / 2, height / 2f, width.toFloat(), height.toFloat()))
        createBricks()
        powerups.clear()
        lasers.clear()
        
        paddle = Paddle(width / 2f - Paddle.BASE_WIDTH / 2, height - 160f, width.toFloat())
        initLevelFeatures()
        
        levelComplete = false
        levelTransitionTimer = 0
        combo = 0
    }
    
    fun drawToCanvas(canvas: Canvas) {
        when (state) {
            GameState.MENU -> drawMenu(canvas)
            GameState.LEVEL_SELECT -> drawLevelSelect(canvas)
            GameState.PLAYING -> drawGame(canvas)
        }
    }
    
    private fun drawMenu(canvas: Canvas) {
        canvas.drawColor(Color.BLACK)
        
        // Title
        paint.color = Color.rgb(255, 215, 0)
        paint.textSize = 144f
        paint.textAlign = Paint.Align.CENTER
        canvas.drawText("ABSURD", width / 2f, 300f, paint)
        canvas.drawText("BREAKOUT", width / 2f, 460f, paint)
        
        paint.textSize = 48f
        paint.color = Color.CYAN
        canvas.drawText("Maximum Chaos Edition", width / 2f, 620f, paint)
        
        startButton.draw(canvas, paint)
        levelSelectButton.draw(canvas, paint)
        
        paint.textSize = 36f
        paint.color = Color.WHITE
        canvas.drawText("Tap and hold sides to move paddle", width / 2f, 1500f, paint)
    }
    
    private fun drawLevelSelect(canvas: Canvas) {
        canvas.drawColor(Color.BLACK)
        
        paint.color = Color.rgb(255, 215, 0)
        paint.textSize = 72f
        paint.textAlign = Paint.Align.CENTER
        canvas.drawText("SELECT LEVEL", width / 2f, 200f, paint)
        
        paint.textSize = 36f
        paint.color = Color.WHITE
        canvas.drawText("Choose your chaos level!", width / 2f, 300f, paint)
        
        levelButtons.forEach { it.draw(canvas, paint) }
        backButton.draw(canvas, paint)
    }
    
    private fun drawGame(canvas: Canvas) {
        canvas.drawColor(Color.BLACK)
        
        // Draw special objects
        gravityZones.forEach { it.draw(canvas, paint) }
        portals.forEach { it.draw(canvas, paint) }
        
        // Draw game objects
        paddle?.draw(canvas, paint)
        balls.forEach { it.draw(canvas, paint) }
        bricks.forEach { it.draw(canvas, paint) }
        powerups.forEach { it.draw(canvas, paint) }
        lasers.forEach { it.draw(canvas, paint) }
        particles.forEach { it.draw(canvas, paint) }
        
        // Draw UI
        paint.textAlign = Paint.Align.LEFT
        paint.textSize = 48f
        paint.color = Color.WHITE
        canvas.drawText("Score: $score", 20f, 60f, paint)
        canvas.drawText("Lives: $lives", 20f, 120f, paint)
        
        paint.textAlign = Paint.Align.CENTER
        val config = getLevelConfig()
        paint.color = Color.rgb(255, 215, 0)
        canvas.drawText("Level $level: ${config.name}", width / 2f, 60f, paint)
        
        if (combo > 1) {
            paint.textSize = 72f
            canvas.drawText("COMBO x$combo!", width / 2f, 200f, paint)
        }
        
        if (levelComplete) {
            paint.textSize = 72f
            paint.color = Color.GREEN
            canvas.drawText("LEVEL COMPLETE!", width / 2f, height / 2f, paint)
            paint.textSize = 48f
            paint.color = Color.WHITE
            canvas.drawText("Advancing to Level ${level + 1}...", width / 2f, height / 2f + 100, paint)
        }
        
        if (gameOver) {
            paint.textSize = 72f
            paint.color = Color.RED
            canvas.drawText("GAME OVER!", width / 2f, height / 2f, paint)
            paint.textSize = 48f
            paint.color = Color.WHITE
            canvas.drawText("Tap to return to menu", width / 2f, height / 2f + 100, paint)
            canvas.drawText("Final Score: $score", width / 2f, height / 2f + 180, paint)
        }
        
        if (gameWon) {
            paint.textSize = 72f
            paint.color = Color.rgb(255, 215, 0)
            canvas.drawText("YOU WIN!", width / 2f, height / 2f, paint)
            paint.textSize = 48f
            paint.color = Color.WHITE
            canvas.drawText("Tap to return to menu", width / 2f, height / 2f + 100, paint)
            canvas.drawText("Final Score: $score", width / 2f, height / 2f + 180, paint)
        }
    }
    
    override fun onTouchEvent(event: MotionEvent): Boolean {
        when (event.action) {
            MotionEvent.ACTION_DOWN, MotionEvent.ACTION_MOVE -> {
                handleTouch(event.x, event.y, event.action == MotionEvent.ACTION_DOWN)
            }
        }
        return true
    }
    
    private fun handleTouch(x: Float, y: Float, isClick: Boolean) {
        when (state) {
            GameState.MENU -> {
                startButton.checkHover(x, y)
                levelSelectButton.checkHover(x, y)
                if (isClick) {
                    if (startButton.isClicked(x, y)) {
                        startGame(1)
                    } else if (levelSelectButton.isClicked(x, y)) {
                        state = GameState.LEVEL_SELECT
                    }
                }
            }
            GameState.LEVEL_SELECT -> {
                levelButtons.forEach { it.checkHover(x, y) }
                backButton.checkHover(x, y)
                if (isClick) {
                    if (backButton.isClicked(x, y)) {
                        state = GameState.MENU
                    } else {
                        levelButtons.forEachIndexed { index, button ->
                            if (button.isClicked(x, y)) {
                                startGame(index + 1)
                            }
                        }
                    }
                }
            }
            GameState.PLAYING -> {
                if (gameOver || gameWon) {
                    if (isClick) state = GameState.MENU
                } else {
                    paddle?.let { pad ->
                        // Move paddle to thumb position
                        val targetX = x - pad.rect.width() / 2
                        pad.rect.left = targetX.coerceIn(0f, width - pad.rect.width())
                        pad.rect.right = pad.rect.left + pad.rect.width()
                        
                        // Shoot laser on tap
                        if (isClick && pad.hasLaser) {
                            pad.shootLaser()?.let { newLasers ->
                                lasers.addAll(newLasers)
                            }
                        }
                    }
                }
            }
        }
    }
    
    enum class GameState {
        MENU, LEVEL_SELECT, PLAYING
    }
    
    data class LevelConfig(
        val name: String,
        val brickTypes: List<String>,
        val hasPortals: Boolean,
        val hasGravity: Boolean,
        val hasChaos: Boolean
    )
    
    inner class GameThread(private val surfaceHolder: SurfaceHolder, private val gameView: GameView) : Thread() {
        private var running = false
        private val targetFPS = 60
        
        fun setRunning(isRunning: Boolean) {
            running = isRunning
        }
        
        override fun run() {
            while (running) {
                val startTime = System.currentTimeMillis()
                var canvas: Canvas? = null
                
                try {
                    canvas = surfaceHolder.lockCanvas()
                    if (canvas != null) {
                        synchronized(surfaceHolder) {
                            gameView.update()
                            gameView.drawToCanvas(canvas)
                        }
                    }
                } finally {
                    canvas?.let { surfaceHolder.unlockCanvasAndPost(it) }
                }
                
                val timeMillis = System.currentTimeMillis() - startTime
                val waitTime = (1000 / targetFPS) - timeMillis
                if (waitTime > 0) {
                    try {
                        sleep(waitTime)
                    } catch (e: InterruptedException) {
                        e.printStackTrace()
                    }
                }
            }
        }
    }
}

