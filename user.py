class User:
    def __init__(self):
        self._balance = 0
        self._tasks = []

    def add_task(self, task):
        self._tasks.append(task)

    def get_tasks(self):
        return self._tasks

    def add_balance(self, amount):
        self._balance += amount

    def reduce_balance(self, amount):
        if amount > self._balance:
            return False
        self._balance -= amount
        return True

    def get_balance(self):
        return self._balance