package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF

class PowerUp(x: Float, y: Float, val type: PowerUpType, private val screenHeight: Float) : GameObject() {
    override val rect = RectF(x, y, x + SIZE, y + SIZE)
    private val speed = 6f
    var active = true
    
    companion object {
        const val SIZE = 40f
    }
    
    override fun update() {
        rect.offset(0f, speed)
        if (rect.top > screenHeight) {
            active = false
        }
    }
    
    override fun draw(canvas: Canvas, paint: Paint) {
        // Draw circle
        paint.color = type.color
        canvas.drawCircle(rect.centerX(), rect.centerY(), SIZE / 2, paint)
        
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 4f
        paint.color = Color.WHITE
        canvas.drawCircle(rect.centerX(), rect.centerY(), SIZE / 2, paint)
        paint.style = Paint.Style.FILL
        
        // Draw letter
        paint.color = Color.BLACK
        paint.textSize = 24f
        paint.textAlign = Paint.Align.CENTER
        val textY = rect.centerY() - (paint.descent() + paint.ascent()) / 2
        canvas.drawText(type.letter, rect.centerX(), textY, paint)
    }
}

enum class PowerUpType(val color: Int, val letter: String) {
    MULTIBALL(Color.CYAN, "M"),
    BIG_PADDLE(Color.GREEN, "B"),
    SMALL_PADDLE(Color.rgb(255, 165, 0), "S"),
    SLOWMO(Color.MAGENTA, "T"),
    LASER(Color.RED, "L"),
    EXPLOSIVE(Color.rgb(139, 0, 0), "E"),
    SHIELD(Color.CYAN, "H"),
    MAGNET(Color.MAGENTA, "M"),
    SPEED_UP(Color.YELLOW, "F")
}

