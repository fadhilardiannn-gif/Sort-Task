from datetime import datetime

class Task:
    def __init__(self, title, deadline, reward):
        self.title = title
        self.deadline = self._parse(deadline)
        self.reward = reward
        self.status = False

    def _parse(self, d):
        try:
            return datetime.strptime(d, "%Y-%m-%d")
        except:
            return None

    def mark_done(self):
        self.status = True

    def is_done(self):
        return self.status

    def is_late(self):
        if not self.deadline:
            return False
        return datetime.now() > self.deadline and not self.status

    def __repr__(self):
        state = "DONE" if self.status else "TODO"
        return f"[{state}] {self.title} | reward={self.reward}"