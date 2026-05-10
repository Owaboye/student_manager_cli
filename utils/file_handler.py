import json
import os

FILE_PATH = 'data/students.json'

def save_data(data):
    try:
        with open(FILE_PATH, 'w') as file:
            json.dump(data, file, indent=4)

    except Exception as e:
        raise Exception(f"Error saving data: {e}")

def load_data():
    try:
        if not os.path.exists(FILE_PATH):
            return []

        with open(FILE_PATH, 'r') as file:

            content = file.read().strip()

            # Prevent JSON crash on empty file
            if not content:
                return []

            return json.loads(content)

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON format in students file")

    except Exception as e:
        raise Exception(f"Error loading data: {e}")