# Standard Library
import os
import shutil
import sqlite3
import unittest

from src.cli import cli


class TestSelectOutputDB(unittest.TestCase):
    def setUp(self):
        self.inputdb = "./tests/data/input.db"
        self.outputdb = "./tests/data/output.db"

    def tearDown(self):
        os.remove(self.outputdb)

    def test_cli(self):
        """
        simple test to check cli generates output.db without error.
        this may break for a variety of reasons.
        """
        assert os.path.isfile(self.outputdb) == False
        cli(
            inputdb=self.inputdb,
            outputdb=self.outputdb,
            habits=["Gym", "Drink", "Sweets", "Coffee"],
        )
        assert os.path.isfile(self.outputdb) == True


def test_convert_num_habit_to_bool_cli(tmp_path):
    inputdb = tmp_path / "input.db"
    outputdb = tmp_path / "output.db"
    shutil.copy("tests/data/input.db", inputdb)
    with sqlite3.connect(inputdb) as db:
        db.execute("UPDATE Repetitions SET value = '999' WHERE id = 3")
    before = inputdb.read_bytes()

    cli(inputdb=str(inputdb), outputdb=str(outputdb), habits=["Tea"], to_bool=True, threshold=1500)

    assert inputdb.read_bytes() == before
    with sqlite3.connect(outputdb) as db:
        assert db.execute("SELECT type FROM Habits WHERE name = 'Tea'").fetchone() == ("0",)
        assert db.execute(
            "SELECT value FROM Repetitions WHERE habit = 6 ORDER BY id"
        ).fetchall() == [
            ("0",),
            ("0",),
        ]
