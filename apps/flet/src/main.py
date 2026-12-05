import random

import flet as ft

START = "I picked a number between 1 and 100."


def main(page: ft.Page):
    page.title = "Guess the number"
    state = {"target": random.randint(1, 100), "tries": 0}
    msg = ft.Text(START)
    count = ft.Text("Attempts: 0")
    entry = ft.TextField(label="Your guess", keyboard_type=ft.KeyboardType.NUMBER)

    def guess(_):
        try:
            v = int(entry.value)
        except (TypeError, ValueError):
            msg.value = "Enter a number."
            page.update()
            return
        state["tries"] += 1
        count.value = f"Attempts: {state['tries']}"
        if v == state["target"]:
            msg.value = f"Correct! It was {state['target']}."
        elif v < state["target"]:
            msg.value = "Higher"
        else:
            msg.value = "Lower"
        page.update()

    def reset(_):
        state["target"] = random.randint(1, 100)
        state["tries"] = 0
        entry.value = ""
        msg.value = START
        count.value = "Attempts: 0"
        page.update()

    page.add(
        ft.Column(
            [msg, entry, ft.Button("Guess", on_click=guess), count, ft.TextButton("New game", on_click=reset)]
        )
    )


ft.run(main)
