package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF

class Laser(x: Float, y: Float, private val screenWidth: Float, private val screenHeight: Float) : GameObject() {
    override val rect = RectF(x, y, x + WIDTH, y + HEIGHT)
    private val speed = 24f
    var active = true
    
    companion object {
        const val WIDTH = 6f
        const val HEIGHT = 30f
    }
    
    override fun update() {
        rect.offset(0f, -speed)
        if (rect.bottom < 0) {
            active = false
        }
    }
    
    override fun draw(canvas: Canvas, paint: Paint) {
        paint.color = Color.RED
        canvas.drawRect(rect, paint)
        paint.color = Color.YELLOW
        canvas.drawRect(rect.left, rect.top, rect.right, rect.top + 10, paint)
    }
}

