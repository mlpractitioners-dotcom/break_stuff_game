package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import kotlin.math.cos
import kotlin.math.sin

class Portal(val x: Float, val y: Float, val color: Int) {
    val rect = RectF(x - RADIUS, y - RADIUS, x + RADIUS, y + RADIUS)
    var partner: Portal? = null
    private var rotation = 0f
    
    companion object {
        const val RADIUS = 80f
    }
    
    fun update() {
        rotation += 4f
        if (rotation >= 360f) rotation = 0f
    }
    
    fun draw(canvas: Canvas, paint: Paint) {
        // Outer ring
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 8f
        paint.color = color
        canvas.drawCircle(x, y, RADIUS, paint)
        
        // Inner swirl effect
        paint.style = Paint.Style.FILL
        for (i in 0..2) {
            val angle = Math.toRadians((rotation + i * 120).toDouble())
            val innerX = x + cos(angle).toFloat() * (RADIUS - 30)
            val innerY = y + sin(angle).toFloat() * (RADIUS - 30)
            canvas.drawCircle(innerX, innerY, 10f, paint)
        }
    }
    
    fun checkCollision(ball: Ball): Boolean {
        val dx = ball.rect.centerX() - x
        val dy = ball.rect.centerY() - y
        val distance = kotlin.math.sqrt(dx * dx + dy * dy)
        return distance < RADIUS
    }
}

