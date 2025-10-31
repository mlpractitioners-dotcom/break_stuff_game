package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.RectF

class Button(x: Float, y: Float, width: Float, height: Float, val text: String, val color: Int) {
    val rect = RectF(x, y, x + width, y + height)
    var isHovered = false
    
    fun checkHover(touchX: Float, touchY: Float): Boolean {
        isHovered = rect.contains(touchX, touchY)
        return isHovered
    }
    
    fun isClicked(touchX: Float, touchY: Float): Boolean {
        return rect.contains(touchX, touchY)
    }
    
    fun draw(canvas: Canvas, paint: Paint) {
        // Draw button background
        paint.color = if (isHovered) lighten(color) else color
        canvas.drawRoundRect(rect, 20f, 20f, paint)
        
        // Draw border
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 6f
        paint.color = Color.WHITE
        canvas.drawRoundRect(rect, 20f, 20f, paint)
        paint.style = Paint.Style.FILL
        
        // Draw text
        paint.color = Color.WHITE
        paint.textSize = 48f
        paint.textAlign = Paint.Align.CENTER
        val textY = rect.centerY() - (paint.descent() + paint.ascent()) / 2
        canvas.drawText(text, rect.centerX(), textY, paint)
    }
    
    private fun lighten(color: Int): Int {
        val r = Color.red(color)
        val g = Color.green(color)
        val b = Color.blue(color)
        return Color.rgb(
            minOf(r + 30, 255),
            minOf(g + 30, 255),
            minOf(b + 30, 255)
        )
    }
}

