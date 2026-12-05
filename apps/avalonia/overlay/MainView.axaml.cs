using System;
using Avalonia.Controls;

namespace guess.Views;

public partial class MainView : UserControl
{
    private const string Start = "I picked a number between 1 and 100.";
    private readonly Random _rng = new();
    private int _target;
    private int _tries;

    public MainView()
    {
        InitializeComponent();
        Reset();
        GuessButton.Click += (_, _) => Guess();
        NewGameButton.Click += (_, _) => Reset();
    }

    private void Reset()
    {
        _target = _rng.Next(1, 101);
        _tries = 0;
        Entry.Text = "";
        Message.Text = Start;
        Count.Text = "Attempts: 0";
    }

    private void Guess()
    {
        if (!int.TryParse(Entry.Text, out var v))
        {
            Message.Text = "Enter a number.";
            return;
        }
        _tries++;
        Count.Text = $"Attempts: {_tries}";
        Message.Text = v == _target ? $"Correct! It was {_target}." : v < _target ? "Higher" : "Lower";
    }
}
