package dev.kaki.compose.guess

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import kotlin.random.Random

@Composable
fun App() {
    MaterialTheme {
        var target by remember { mutableStateOf(Random.nextInt(1, 101)) }
        var tries by remember { mutableStateOf(0) }
        var input by remember { mutableStateOf("") }
        var msg by remember { mutableStateOf("I picked a number between 1 and 100.") }
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text("Guess the number", style = MaterialTheme.typography.headlineSmall)
            Text(msg)
            OutlinedTextField(input, { input = it }, label = { Text("Your guess") }, singleLine = true)
            Button(onClick = {
                val v = input.toIntOrNull()
                if (v == null) {
                    msg = "Enter a number."
                } else {
                    tries++
                    msg = if (v == target) "Correct! It was $target." else if (v < target) "Higher" else "Lower"
                }
            }) { Text("Guess") }
            Text("Attempts: $tries")
            TextButton(onClick = {
                target = Random.nextInt(1, 101); tries = 0; input = ""
                msg = "I picked a number between 1 and 100."
            }) { Text("New game") }
        }
    }
}
