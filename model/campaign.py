from collections import defaultdict

""" 
This class is to keep track of all the collections related to a Campaign.
"""


class Campaign:
    def __init__(self, name: str) -> None:
        self.name = name
        self.total_collection = 0
        # Donor collection is created to future extensibility.
        # This will help in creating a report of all the donors of each Campaign
        self.donor_collections = defaultdict(int)

    def collect(self, donor: str, amount: int) -> None:
        self.donor_collections[donor] += amount
        self.total_collection += amount
