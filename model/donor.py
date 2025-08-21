
""" 
This class is to keep track of all the Donors, monthly limits and all the donations
"""


class Donor:
    def __init__(self, name: str, amount_limit: int) -> None:
        self.name = name
        self.limit = amount_limit
        self.donations_received = []

    # Donate function return bool to represent if the donation is
    # success of if the limit is reached and the request is ignored.
    def donate(self, amount) -> bool:
        if self.can_donate(amount):
            self.donations_received.append(amount)
            return True
        return False

    def can_donate(self, amount) -> bool:
        return sum(self.donations_received) + amount <= self.limit

    def get_total_donations(self) -> int:
        return sum(self.donations_received)

    def get_average_donations(self) -> float:
        if self.donations_received:
            return sum(self.donations_received) // len(self.donations_received)
        else:
            return 0
