from user import User
from task import Task
from finance import Finance
from analytics import Analytics
from utils import input_int, line

class Manager:
    def __init__(self):
        self.user = User()
        self.finance = Finance()

    def start(self):
        while True:
            line()
            print("1. Add Task")
            print("2. Complete Task")
            print("3. Show Tasks")
            print("4. Finance Report")
            print("5. Analytics")
            print("0. Exit")

            c = input("choose: ")

            if c == "1":
                self._add_task()
            elif c == "2":
                self._complete_task()
            elif c == "3":
                self._show_tasks()
            elif c == "4":
                self._finance()
            elif c == "5":
                self._analytics()
            elif c == "0":
                break

    def _add_task(self):
        title = input("title: ")
        deadline = input("deadline (YYYY-MM-DD): ")
        reward = input_int("reward: ")

        t = Task(title, deadline, reward)
        self.user.add_task(t)

    def _complete_task(self):
        tasks = self.user.get_tasks()
        for i, t in enumerate(tasks):
            print(i, t)

        idx = input_int("index: ")
        if 0 <= idx < len(tasks):
            t = tasks[idx]
            if not t.is_done():
                t.mark_done()
                self.user.add_balance(t.reward)
                self.finance.add_record(t.title, t.reward)

    def _show_tasks(self):
        for t in self.user.get_tasks():
            print(t)

    def _finance(self):
        print("balance:", self.user.get_balance())
        for r in self.finance.history():
            print(r)

    def _analytics(self):
        data = Analytics(self.user.get_tasks()).report()
        print("completion:", data["completion"], "%")
        print("late tasks:", data["late"])
