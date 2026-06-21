"""Offline tests for the number guessing game."""

from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase
from unittest.mock import patch

import guessing_game


class GuessingGameTests(TestCase):
    def test_numeric_shortcut_selects_hard_mode(self):
        with patch("builtins.input", return_value="3"), redirect_stdout(StringIO()):
            name, settings = guessing_game.choose_difficulty()

        self.assertEqual(name, "hard")
        self.assertEqual(settings, {"maximum": 100, "guesses": 7})

    def test_difficulty_name_is_case_insensitive(self):
        with patch("builtins.input", return_value="Medium"), redirect_stdout(StringIO()):
            name, _ = guessing_game.choose_difficulty()

        self.assertEqual(name, "medium")

    def test_invalid_guess_is_retried(self):
        answers = iter(["hello", "20", "7"])
        output = StringIO()

        with patch("builtins.input", side_effect=answers), redirect_stdout(output):
            guess = guessing_game.get_guess(10)

        self.assertEqual(guess, 7)
        self.assertIn("Please enter a whole number.", output.getvalue())
        self.assertIn("between 1 and 10", output.getvalue())

    def test_winning_first_guess_reports_one_guess(self):
        answers = iter(["easy", "6"])
        output = StringIO()

        with (
            patch("builtins.input", side_effect=answers),
            patch("guessing_game.random.randint", return_value=6),
            redirect_stdout(output),
        ):
            guessing_game.play_game()

        self.assertIn("You got it in 1 guess!", output.getvalue())


if __name__ == "__main__":
    import unittest

    unittest.main()
