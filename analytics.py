class Analytics:
    def __init__(self, tasks):
        self.tasks = tasks

    def completion_rate(self):
        if not self.tasks:
            return 0
        done = len([t for t in self.tasks if t.is_done()])
        return (done / len(self.tasks)) * 100

    def late_tasks(self):
        return [t for t in self.tasks if t.is_late()]

    def report(self):
        return {
            "completion": round(self.completion_rate(), 2),
            "late": len(self.late_tasks())
        }


# =========================