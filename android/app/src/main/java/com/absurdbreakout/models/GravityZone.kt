package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import kotlin.math.sin

class GravityZone(val x: Float, val y: Float, private val direction: Direction) {
    private val radius = RADIUS
    private var pulse = 0f
    
    companion object {
        const val RADIUS = 120f
    }
    
    enum class Direction {
        UP, DOWN, LEFT, RIGHT
    }
    
    fun update() {
        pulse += 0.1f
        if (pulse >= Math.PI * 2) pulse = 0f
    }
    
    fun draw(canvas: Canvas, paint: Paint) {
        val size = radius + sin(pulse.toDouble()).toFloat() * 10
        
        // Draw zone
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 4f
        paint.color = Color.BLUE
        canvas.drawCircle(x, y, size, paint)
        
        // Draw arrow
        paint.style = Paint.Style.FILL
        val arrowPath = Path()
        
        when (direction) {
            Direction.UP -> {
                paint.color = Color.BLUE
                canvas.drawLine(x, y + 20, x, y - 20, paint)
                arrowPath.moveTo(x, y - 30)
                arrowPath.lineTo(x - 10, y - 20)
                arrowPath.lineTo(x + 10, y - 20)
                arrowPath.close()
            }
            Direction.DOWN -> {
                canvas.drawLine(x, y - 20, x, y + 20, paint)
                arrowPath.moveTo(x, y + 30)
                arrowPath.lineTo(x - 10, y + 20)
                arrowPath.lineTo(x + 10, y + 20)
                arrowPath.close()
            }
            Direction.LEFT -> {
                canvas.drawLine(x + 20, y, x - 20, y, paint)
                arrowPath.moveTo(x - 30, y)
                arrowPath.lineTo(x - 20, y - 10)
                arrowPath.lineTo(x - 20, y + 10)
                arrowPath.close()
            }
            Direction.RIGHT -> {
                canvas.drawLine(x - 20, y, x + 20, y, paint)
                arrowPath.moveTo(x + 30, y)
                arrowPath.lineTo(x + 20, y - 10)
                arrowPath.lineTo(x + 20, y + 10)
                arrowPath.close()
            }
        }
        
        canvas.drawPath(arrowPath, paint)
    }
    
    fun applyForce(ball: Ball) {
        val dx = x - ball.rect.centerX()
        val dy = y - ball.rect.centerY()
        val distance = kotlin.math.sqrt(dx * dx + dy * dy)
        
        if (distance < radius) {
            val force = 1f
            when (direction) {
                Direction.UP -> ball.speedY -= force
                Direction.DOWN -> ball.speedY += force
                Direction.LEFT -> ball.speedX -= force
                Direction.RIGHT -> ball.speedX += force
            }
        }
    }
}

