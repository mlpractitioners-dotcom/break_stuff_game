package com.absurdbreakout.models

import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.RectF

abstract class GameObject {
    abstract val rect: RectF
    abstract fun update()
    abstract fun draw(canvas: Canvas, paint: Paint)
}

