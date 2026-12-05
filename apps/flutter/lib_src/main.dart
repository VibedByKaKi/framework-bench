import 'dart:math';
import 'package:flutter/material.dart';

void main() => runApp(const GuessApp());

class GuessApp extends StatelessWidget {
  const GuessApp({super.key});
  @override
  Widget build(BuildContext context) => const MaterialApp(
        title: 'Guess the number',
        home: GuessPage(),
      );
}

class GuessPage extends StatefulWidget {
  const GuessPage({super.key});
  @override
  State<GuessPage> createState() => _GuessPageState();
}

class _GuessPageState extends State<GuessPage> {
  final _rng = Random();
  final _ctl = TextEditingController();
  late int _target;
  int _tries = 0;
  String _msg = '';

  @override
  void initState() {
    super.initState();
    _reset();
  }

  void _reset() {
    _target = 1 + _rng.nextInt(100);
    _tries = 0;
    _msg = 'I picked a number between 1 and 100.';
    _ctl.clear();
  }

  void _guess() {
    final v = int.tryParse(_ctl.text);
    setState(() {
      if (v == null) {
        _msg = 'Enter a number.';
        return;
      }
      _tries++;
      _msg = v == _target
          ? 'Correct! It was $_target.'
          : (v < _target ? 'Higher' : 'Lower');
    });
  }

  @override
  Widget build(BuildContext context) => Scaffold(
        appBar: AppBar(title: const Text('Guess the number')),
        body: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(children: [
            Text(_msg),
            TextField(
                controller: _ctl,
                keyboardType: TextInputType.number,
                onSubmitted: (_) => _guess()),
            const SizedBox(height: 8),
            ElevatedButton(onPressed: _guess, child: const Text('Guess')),
            Text('Attempts: $_tries'),
            TextButton(
                onPressed: () => setState(_reset),
                child: const Text('New game')),
          ]),
        ),
      );
}
