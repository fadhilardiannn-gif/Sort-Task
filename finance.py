class Finance:
    def __init__(self):
        self._records = []

    def add_record(self, label, amount):
        self._records.append({
            "label": label,
            "amount": amount
        })

    def total(self):
        return sum(r["amount"] for r in self._records)

    def history(self):
        return self._records