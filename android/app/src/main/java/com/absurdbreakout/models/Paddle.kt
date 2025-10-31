package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF

class Paddle(x: Float, y: Float, private val screenWidth: Float) : GameObject() {
    override val rect = RectF(x, y, x + BASE_WIDTH, y + HEIGHT)
    var baseWidth = BASE_WIDTH
    var width = BASE_WIDTH
    var speed = SPEED
    var hasLaser = false
    var laserCooldown = 0
    var hasShield = false
    var shieldTime = 0
    var magnetActive = false
    var magnetTime = 0
    
    companion object {
        const val BASE_WIDTH = 240f
        const val HEIGHT = 30f
        const val SPEED = 20f
    }
    
    fun moveLeft() {
        if (rect.left > 0) {
            rect.offset(-speed, 0f)
        }
    }
    
    fun moveRight() {
        if (rect.right < screenWidth) {
            rect.offset(speed, 0f)
        }
    }
    
    override fun update() {
        updateSize()
        
        if (laserCooldown > 0) laserCooldown--
        
        if (shieldTime > 0) {
            shieldTime--
            if (shieldTime <= 0) hasShield = false
        }
        
        if (magnetTime > 0) {
            magnetTime--
            if (magnetTime <= 0) magnetActive = false
        }
    }
    
    private fun updateSize() {
        val oldCenter = rect.centerX()
        rect.right = rect.left + width
        val newCenter = rect.centerX()
        rect.offset(oldCenter - newCenter, 0f)
    }
    
    override fun draw(canvas: Canvas, paint: Paint) {
        // Draw shield
        if (hasShield) {
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 6f
            paint.color = Color.CYAN
            canvas.drawRoundRect(
                rect.left - 20, rect.top - 20,
                rect.right + 20, rect.bottom + 20,
                20f, 20f, paint
            )
            paint.style = Paint.Style.FILL
        }
        
        // Draw paddle
        paint.color = if (magnetActive) Color.MAGENTA else Color.BLUE
        canvas.drawRoundRect(rect, 10f, 10f, paint)
        
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 4f
        paint.color = Color.WHITE
        canvas.drawRoundRect(rect, 10f, 10f, paint)
        paint.style = Paint.Style.FILL
        
        // Draw laser cannons
        if (hasLaser) {
            paint.color = Color.RED
            canvas.drawRect(rect.left + 20, rect.top - 10, rect.left + 30, rect.top, paint)
            canvas.drawRect(rect.right - 30, rect.top - 10, rect.right - 20, rect.top, paint)
        }
    }
    
    fun shootLaser(): List<Laser>? {
        if (!hasLaser || laserCooldown > 0) return null
        laserCooldown = 15
        return listOf(
            Laser(rect.centerX() - 25, rect.top, screenWidth, 0f),
            Laser(rect.centerX() + 25, rect.top, screenWidth, 0f)
        )
    }
}

