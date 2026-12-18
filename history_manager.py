
import json
import os

class ContentHistory:

    def __init__(self):
        self.history = []
        self.filename = "history.json"
        self.load()

    def add(self, content_type, topic, output):
        self.history.append({
            "type": content_type,
            "topic": topic,
            "output": output
        })

    def view(self):
        if not self.history:
            print("\nNo history available yet!")
        else:
            print("\n========== CONTENT HISTORY ==========")
            for item in self.history:
                print("\nType:", item["type"])
                print("Topic:", item["topic"])
                print("Output:", item["output"])
            print("===================================")

    def save(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)

    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.history = json.load(file)
            except json.JSONDecodeError:
                self.history = []
