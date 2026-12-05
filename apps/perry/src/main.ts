import { App, VStack, Text, TextField, Button, State, stateBindTextfield } from "perry/ui"

const start = "I picked a number between 1 and 100."
let target = 1 + Math.floor(Math.random() * 100)
const msg = State(start)
const tries = State(0)
const input = State("")
const field = TextField("Your guess", (v: string) => input.set(v))
stateBindTextfield(input, field)

function guess() {
    const v = parseInt(input.value, 10)
    if (isNaN(v)) {
        msg.set("Enter a number.")
        return
    }
    tries.set(tries.value + 1)
    msg.set(v === target ? `Correct! It was ${target}.` : v < target ? "Higher" : "Lower")
}

function reset() {
    target = 1 + Math.floor(Math.random() * 100)
    tries.set(0)
    input.set("")
    msg.set(start)
}

App({
    title: "Guess the number",
    width: 400,
    height: 360,
    body: VStack(12, [
        Text(`${msg.value}`),
        field,
        Button("Guess", guess),
        Text(`Attempts: ${tries.value}`),
        Button("New game", reset),
    ]),
})
