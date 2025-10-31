package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.RectF
import kotlin.random.Random

class Particle(x: Float, y: Float, val color: Int) : GameObject() {
    private val size = Random.nextFloat() * 8 + 4
    override val rect = RectF(x, y, x + size, y + size)
    private var vx = Random.nextFloat() * 16 - 8
    private var vy = Random.nextFloat() * 16 - 8
    private var lifetime = Random.nextInt(20, 50)
    private val maxLifetime = lifetime
    
    override fun update() {
        rect.offset(vx, vy)
        vy += 0.4f // Gravity
        lifetime--
    }
    
    override fun draw(canvas: Canvas, paint: Paint) {
        if (lifetime > 0) {
            val alpha = (255 * (lifetime.toFloat() / maxLifetime)).toInt()
            val currentSize = size * (lifetime.toFloat() / maxLifetime)
            paint.color = (color and 0x00FFFFFF) or (alpha shl 24)
            canvas.drawCircle(rect.centerX(), rect.centerY(), currentSize, paint)
        }
    }
    
    fun isAlive() = lifetime > 0
}

