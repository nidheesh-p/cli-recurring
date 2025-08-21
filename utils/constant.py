# Command to add a campaign and to add a donor
COMMANDS_ADD = "Add"

# Command to set up a recurring donation for a given donor to a given campaign
COMMANDS_DONATE = "Donate"

# List of all the supported top level commands
COMMANDS = [COMMANDS_ADD, COMMANDS_DONATE]

# Parameter for adding a Donor name with the limit
PARAMS_ADD_DONOR = "Donor"

# Parameter for adding a new Campaign
PARAMS_ADD_CAMPAIGN = "Campaign"

# List of all the parameters expected for the "Add" command
PARAMS_ADD = [PARAMS_ADD_DONOR, PARAMS_ADD_CAMPAIGN]


# Error codes
ERROR_INVALID_INPUT = 1
ERROR_INVALID_COMMAND = 2
ERROR_INVALID_PARAM = 3
ERROR_MISSING_PARAM = 4
