from utils.constant import PARAMS_ADD_DONOR, PARAMS_ADD_CAMPAIGN, PARAMS_ADD
from utils.error_definition import MissingParameterError, InvalidParameterError
from utils.utils import parse_amount
from model.donor import Donor
from model.campaign import Campaign


def handle_add(params, donors, campaigns):
    if params[1] not in PARAMS_ADD:
        raise InvalidParameterError(f"Invalid Add parameter: {params[1]}")

    if params[1] == PARAMS_ADD_DONOR:
        if len(params) < 4:
            raise MissingParameterError(
                "Limit value missing in `Add Donor` command")
        name = params[2]
        currency, limit = parse_amount(params[3])
        # Ignoring 'currency' now with an assumption that we support only USD now.
        donors[name] = Donor(name, limit)
    elif params[1] == PARAMS_ADD_CAMPAIGN:
        if len(params) < 3:
            raise MissingParameterError(
                "Campaign name missing in `Add Campaign` command")
        name = params[2]
        campaigns[name] = Campaign(name)


def handle_donate(params, donors, campaigns):
    if len(params) < 4:
        raise MissingParameterError("Missing parameters in `Donate` command")
    donor_name, campaign_name, str_amount = params[1], params[2], params[3]
    currency, amount = parse_amount(str_amount)  # ignoring currency now.
    donor = donors.get(donor_name)
    campaign = campaigns.get(campaign_name)
    if not donor:
        raise InvalidParameterError(f"Unknown donor: {donor_name}")
    if not campaign:
        raise InvalidParameterError(f"Unknown campaign: {campaign_name}")

    if donor.donate(amount):
        campaign.collect(donor.name, amount)
    """ If the donor.donate return False, it means the donate amount 
        is over the limit. So, ignoring the donate request and proceed 
        with the next request.
    """
