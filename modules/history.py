
import os
import json
from pathlib import Path
from datetime import datetime


class CalculationHistory:

    def __init__(self):

        app_data = Path(
            os.environ.get(
                "APPDATA",
                Path.home() / "AppData" / "Roaming"
            )
        )

        self.data_folder = app_data / "SmartCalc"

        self.data_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        self.file_path = self.data_folder / "history.json"

        self.history = []

        self.load()

class CalculationHistory:

    def __init__(self):

        self.data_folder = Path(__file__).resolve().parent.parent / "data"

        self.data_folder.mkdir(exist_ok=True)

        self.file_path = self.data_folder / "history.json"

        self.history = []

        self.load()

    def load(self):

        if not self.file_path.exists():
            self.save()
            return

        try:

            with open(self.file_path, "r", encoding="utf-8") as file:
                self.history = json.load(file)

            if not isinstance(self.history, list):
                self.history = []

        except (json.JSONDecodeError, OSError):

            self.history = []

    def add(self, expression, result):

        entry = {
            "expression": expression,
            "result": str(result),
            "timestamp": datetime.now().isoformat(timespec="seconds")
        }

        self.history.append(entry)

        self.save()

    def get_all(self):

        return list(reversed(self.history))

    def clear(self):

        self.history.clear()

        self.save()

    def save(self):

        try:

            with open(self.file_path, "w", encoding="utf-8") as file:

                json.dump(
                    self.history,
                    file,
                    indent=4
                )

        except OSError as error:

            print("Could not save history:", error)
