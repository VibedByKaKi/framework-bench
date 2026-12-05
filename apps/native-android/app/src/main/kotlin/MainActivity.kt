package dev.kaki.nativeapp.guess

import android.app.Activity
import android.os.Bundle
import android.text.InputType
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import kotlin.random.Random

class MainActivity : Activity() {
    private var target = 0
    private var tries = 0

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val pad = (16 * resources.displayMetrics.density).toInt()
        val msg = TextView(this)
        val count = TextView(this)
        val input = EditText(this).apply {
            inputType = InputType.TYPE_CLASS_NUMBER
            hint = "Your guess"
        }
        fun reset() {
            target = Random.nextInt(1, 101)
            tries = 0
            input.setText("")
            msg.text = "I picked a number between 1 and 100."
            count.text = "Attempts: 0"
        }
        val guess = Button(this).apply {
            text = "Guess"
            setOnClickListener {
                val v = input.text.toString().toIntOrNull()
                if (v == null) {
                    msg.text = "Enter a number."
                } else {
                    tries++
                    count.text = "Attempts: $tries"
                    msg.text = if (v == target) "Correct! It was $target." else if (v < target) "Higher" else "Lower"
                }
            }
        }
        val again = Button(this).apply {
            text = "New game"
            setOnClickListener { reset() }
        }
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(pad, pad, pad, pad)
            addView(msg)
            addView(input)
            addView(guess)
            addView(count)
            addView(again)
        }
        setContentView(root)
        reset()
    }
}
