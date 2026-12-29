import contextlib
import io
import unittest
from unittest import mock

import vanya_mobile


class MobileTests(unittest.TestCase):
    def run_with_input(self, answers, function):
        output = io.StringIO()
        with (
            mock.patch("builtins.input", side_effect=answers),
            mock.patch.object(vanya_mobile, "clear_screen"),
            contextlib.redirect_stdout(output),
        ):
            function()
        return output.getvalue()

    def test_calculator_evaluates_basic_expression(self):
        output = self.run_with_input(["2 + 2", "exit"], vanya_mobile.calculator)

        self.assertIn("= 4", output)

    def test_calculator_rejects_non_calculator_characters(self):
        output = self.run_with_input(
            ["print(1)", "exit"], vanya_mobile.calculator
        )

        self.assertIn("Можно использовать только числа", output)

    def test_guess_number_reports_correct_guess(self):
        with mock.patch.object(vanya_mobile.random, "randint", return_value=7):
            output = self.run_with_input(["7"], vanya_mobile.guess_number)

        self.assertIn("Верно! Загаданное число — 7.", output)

    def test_settings_displays_version(self):
        output = self.run_with_input(["1", ""], vanya_mobile.settings)

        self.assertIn(f"Vanya OS Mobile Edition {vanya_mobile.VERSION}", output)


if __name__ == "__main__":
    unittest.main()
