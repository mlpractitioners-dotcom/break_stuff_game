package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import kotlin.random.Random

class Ball(x: Float, y: Float, private val screenWidth: Float, private val screenHeight: Float) : GameObject() {
    override val rect = RectF(x, y, x + SIZE, y + SIZE)
    var speedX = INITIAL_SPEED_X
    var speedY = INITIAL_SPEED_Y
    var active = true
    var explosive = false
    var explosiveTime = 0
    var portalCooldown = 0
    
    private val trail = mutableListOf<Pair<Float, Float>>()
    
    companion object {
        const val SIZE = 20f
        const val INITIAL_SPEED_X = 12f
        const val INITIAL_SPEED_Y = -12f
        const val MAX_TRAIL_LENGTH = 10
    }
    
    override fun update() {
        if (!active) return
        
        rect.offset(speedX, speedY)
        
        // Add to trail
        trail.add(Pair(rect.centerX(), rect.centerY()))
        if (trail.size > MAX_TRAIL_LENGTH) {
            trail.removeAt(0)
        }
        
        // Bounce off walls
        if (rect.left <= 0 || rect.right >= screenWidth) {
            speedX = -speedX
            rect.offset(speedX, 0f) // Prevent sticking
        }
        
        if (rect.top <= 0) {
            speedY = -speedY
            rect.offset(0f, speedY)
        }
        
        // Ball falls off bottom
        if (rect.top >= screenHeight) {
            active = false
        }
        
        // Update explosive timer
        if (explosiveTime > 0) {
            explosiveTime--
            if (explosiveTime <= 0) {
                explosive = false
            }
        }
        
        // Update portal cooldown
        if (portalCooldown > 0) {
            portalCooldown--
        }
    }
    
    override fun draw(canvas: Canvas, paint: Paint) {
        // Draw trail
        for ((index, pos) in trail.withIndex()) {
            val alpha = (255 * (index.toFloat() / MAX_TRAIL_LENGTH)).toInt()
            val trailColor = if (explosive) Color.argb(alpha, 255, 165, 0) else Color.argb(alpha, 0, 255, 255)
            paint.color = trailColor
            val radius = SIZE / 2 * (index.toFloat() / MAX_TRAIL_LENGTH)
            canvas.drawCircle(pos.first, pos.second, radius, paint)
        }
        
        // Draw ball
        paint.color = if (explosive) Color.rgb(255, 165, 0) else Color.WHITE
        canvas.drawCircle(rect.centerX(), rect.centerY(), SIZE / 2, paint)
        
        if (explosive) {
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 3f
            paint.color = Color.RED
            canvas.drawCircle(rect.centerX(), rect.centerY(), SIZE / 2, paint)
            paint.style = Paint.Style.FILL
        }
    }
    
    fun bounceY() {
        speedY = -speedY
    }
    
    fun bounceX() {
        speedX = -speedX
    }
    
    fun reset(x: Float, y: Float) {
        rect.set(x, y, x + SIZE, y + SIZE)
        speedX = INITIAL_SPEED_X
        speedY = INITIAL_SPEED_Y
        active = true
        trail.clear()
        portalCooldown = 0
    }
}

