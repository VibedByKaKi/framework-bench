package main

import (
	"fmt"
	"math/rand"
	"strconv"

	"fyne.io/fyne/v2"
	"fyne.io/fyne/v2/app"
	"fyne.io/fyne/v2/container"
	"fyne.io/fyne/v2/widget"
)

const start = "I picked a number between 1 and 100."

func main() {
	a := app.NewWithID("dev.kaki.fyne.guess")
	w := a.NewWindow("Guess the number")

	target := 1 + rand.Intn(100)
	tries := 0
	msg := widget.NewLabel(start)
	count := widget.NewLabel("Attempts: 0")
	entry := widget.NewEntry()
	entry.SetPlaceHolder("Your guess")

	guess := widget.NewButton("Guess", func() {
		v, err := strconv.Atoi(entry.Text)
		if err != nil {
			msg.SetText("Enter a number.")
			return
		}
		tries++
		count.SetText(fmt.Sprintf("Attempts: %d", tries))
		switch {
		case v == target:
			msg.SetText(fmt.Sprintf("Correct! It was %d.", target))
		case v < target:
			msg.SetText("Higher")
		default:
			msg.SetText("Lower")
		}
	})
	again := widget.NewButton("New game", func() {
		target = 1 + rand.Intn(100)
		tries = 0
		entry.SetText("")
		msg.SetText(start)
		count.SetText("Attempts: 0")
	})

	w.SetContent(container.NewVBox(msg, entry, guess, count, again))
	w.Resize(fyne.NewSize(400, 300))
	w.ShowAndRun()
}
