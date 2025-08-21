"""
 This function create a list of strings which will be printed as a final report.
 For simplicity in formatting, adding all the rows in the
 report as separate line in a list which is joined to create the final string output.
"""


def generate_report(donors, campaigns):
    records = []
    records.append("Donors:")
    for donor_name in sorted(donors.keys()):
        donor = donors[donor_name]
        records.append(
            f"{donor.name}: Total: ${donor.get_total_donations()} Average: ${donor.get_average_donations()}")
    records.append("\n")

    records.append("Campaigns:")
    for campaign_name in sorted(campaigns.keys()):
        campaign = campaigns[campaign_name]
        records.append(
            f"{campaign.name}: Total : ${campaign.total_collection}")

    return "\n".join(records)
