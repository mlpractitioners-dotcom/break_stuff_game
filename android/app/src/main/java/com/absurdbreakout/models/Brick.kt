package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF
import kotlin.random.Random

class Brick(x: Float, y: Float, val type: BrickType) : GameObject() {
    override val rect = RectF(x, y, x + WIDTH, y + HEIGHT)
    var alive = true
    var health = 1
    var maxHealth = 1
    var vx = 0f
    var regenerateTimer = 0
    var color: Int
    
    companion object {
        const val WIDTH = 120f
        const val HEIGHT = 40f
        const val PADDING = 8f
        
        val COLORS = listOf(
            Color.RED, Color.rgb(255, 165, 0), Color.YELLOW,
            Color.GREEN, Color.CYAN, Color.BLUE,
            Color.MAGENTA, Color.rgb(255, 192, 203)
        )
    }
    
    init {
        when (type) {
            BrickType.ARMORED -> {
                health = 3
                maxHealth = 3
                color = Color.DKGRAY
            }
            BrickType.EXPLOSIVE -> {
                color = Color.RED
            }
            BrickType.MOVING -> {
                color = Color.MAGENTA
                vx = if (Random.nextBoolean()) 2f else -2f
            }
            BrickType.REGENERATING -> {
                color = Color.GREEN
                regenerateTimer = 180
            }
            BrickType.BOSS -> {
                health = 10
                maxHealth = 10
                color = Color.rgb(139, 0, 0)
                rect.right = rect.left + (WIDTH * 3)
            }
            else -> {
                color = COLORS.random()
            }
        }
    }
    
    override fun update() {
        // Moving bricks
        if (type == BrickType.MOVING && alive) {
            rect.offset(vx, 0f)
            if (rect.left <= 50 || rect.right >= 550) {
                vx = -vx
            }
        }
        
        // Regenerating bricks
        if (type == BrickType.REGENERATING && !alive) {
            regenerateTimer--
            if (regenerateTimer <= 0) {
                alive = true
                health = 1
                regenerateTimer = 180
            }
        }
    }
    
    override fun draw(canvas: Canvas, paint: Paint) {
        if (alive) {
            // Draw brick with health-based color
            var drawColor = color
            if (type == BrickType.ARMORED) {
                val intensity = (255 * (health.toFloat() / maxHealth)).toInt()
                drawColor = Color.rgb(intensity / 2, intensity / 2, intensity)
            } else if (type == BrickType.BOSS) {
                val red = (139 * (health.toFloat() / maxHealth)).toInt()
                drawColor = Color.rgb(red, 0, 0)
            }
            
            paint.color = drawColor
            canvas.drawRoundRect(rect, 5f, 5f, paint)
            
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 2f
            paint.color = Color.WHITE
            canvas.drawRoundRect(rect, 5f, 5f, paint)
            paint.style = Paint.Style.FILL
            
            // Draw health bar for multi-hit bricks
            if (health > 1) {
                val barWidth = (rect.width() - 8) * (health.toFloat() / maxHealth)
                paint.color = Color.GREEN
                canvas.drawRect(
                    rect.left + 4, rect.top + 4,
                    rect.left + 4 + barWidth, rect.top + 10,
                    paint
                )
            }
        } else if (type == BrickType.REGENERATING && regenerateTimer > 0) {
            // Ghost brick
            paint.alpha = 50
            paint.color = color
            canvas.drawRoundRect(rect, 5f, 5f, paint)
            paint.alpha = 255
        }
    }
    
    fun hit(): Boolean {
        health--
        if (health <= 0) {
            alive = false
            return true
        }
        return false
    }
}

enum class BrickType {
    NORMAL, EXPLOSIVE, ARMORED, MOVING, REGENERATING, BOSS
}

