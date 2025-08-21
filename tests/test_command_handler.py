import unittest
from command_handler import handle_add, handle_donate
from utils.error_definition import MissingParameterError, InvalidParameterError


class TestCommandHandler(unittest.TestCase):
    def setUp(self):
        self.donors = {}
        self.campaigns = {}

    # handle_add tests

    def test_add_donor_success(self):
        params = ["Add", "Donor", "Nidheesh", "$100"]
        handle_add(params, self.donors, self.campaigns)
        self.assertIn("Nidheesh", self.donors)
        self.assertEqual(self.donors["Nidheesh"].name, "Nidheesh")
        self.assertEqual(self.donors["Nidheesh"].limit, 100)

    def test_add_campaign_success(self):
        params = ["Add", "Campaign", "CancerFund"]
        handle_add(params, self.donors, self.campaigns)
        self.assertIn("CancerFund", self.campaigns)
        self.assertEqual(self.campaigns["CancerFund"].name, "CancerFund")

    def test_add_donor_missing_limit(self):
        params = ["Add", "Donor", "Victor"]
        with self.assertRaises(MissingParameterError):
            handle_add(params, self.donors, self.campaigns)

    def test_add_campaign_missing_name(self):
        params = ["Add", "Campaign"]
        with self.assertRaises(MissingParameterError):
            handle_add(params, self.donors, self.campaigns)

    def test_add_invalid_parameter(self):
        params = ["Add", "SomethingElse", "Test"]
        with self.assertRaises(InvalidParameterError):
            handle_add(params, self.donors, self.campaigns)

    # handle_donate tests

    def test_donate_success(self):
        # Setup donor and campaign
        handle_add(["Add", "Donor", "Nidheesh", "$100"],
                   self.donors, self.campaigns)
        handle_add(["Add", "Campaign", "CancerFund"],
                   self.donors, self.campaigns)
        params = ["Donate", "Nidheesh", "CancerFund", "$50"]

        prev_total_donations = self.donors["Nidheesh"].get_total_donations()
        prev_total_donor_collections = self.campaigns["CancerFund"].donor_collections["Nidheesh"]
        handle_donate(params, self.donors, self.campaigns)
        self.assertEqual(self.donors["Nidheesh"].get_total_donations(),
                         prev_total_donations + 50)
        self.assertEqual(
            self.campaigns["CancerFund"].donor_collections["Nidheesh"], prev_total_donor_collections + 50)

    def test_donate_over_limit(self):
        handle_add(["Add", "Donor", "Nidheesh", "$30"],
                   self.donors, self.campaigns)
        handle_add(["Add", "Campaign", "CancerFund"],
                   self.donors, self.campaigns)
        params = ["Donate", "Nidheesh", "CancerFund", "$50"]
        handle_donate(params, self.donors, self.campaigns)
        # Donation should be ignored
        self.assertEqual(self.donors["Nidheesh"].get_total_donations(), 0)
        self.assertNotIn(
            "Nidheesh", self.campaigns["CancerFund"].donor_collections)

    def test_donate_missing_params(self):
        params = ["Donate", "Nidheesh", "CancerFund"]
        with self.assertRaises(MissingParameterError):
            handle_donate(params, self.donors, self.campaigns)

    def test_donate_unknown_donor(self):
        handle_add(["Add", "Campaign", "CancerFund"],
                   self.donors, self.campaigns)
        params = ["Donate", "Victor", "CancerFund", "$10"]
        with self.assertRaises(InvalidParameterError):
            handle_donate(params, self.donors, self.campaigns)

    def test_donate_unknown_campaign(self):
        handle_add(["Add", "Donor", "Nidheesh", "$100"],
                   self.donors, self.campaigns)
        params = ["Donate", "Nidheesh", "UnknownFund", "$10"]
        with self.assertRaises(InvalidParameterError):
            handle_donate(params, self.donors, self.campaigns)


if __name__ == "__main__":
    unittest.main()
