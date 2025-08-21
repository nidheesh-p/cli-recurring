# GoFundMe Recurring Donation System

Owner: Nidheesh Puthalath
Date: 08/20/2025
Built for: Take home coding assessment for the GoFundMe Staff Software Engineer position.

A simple command-line application to manage donors, campaigns, and recurring donations. The system processes commands to add donors/campaigns and collect donations. The system will enforce donor limits and ignore any donations if it goes over the limit. After processing all the commands, the system will generate a summary reports.

## Features supported

- Add donors with donation limits
- Add campaigns
- Record donations and enforcing donor limits
- Generate summary reports for donors and campaigns
- Command-line and file input support
- Custom error handling

## Out of scope

- Currencies outside dollar
- Scheduling the program to run ar a frequent interval

## Project Folder Structure

```
gfm-recurring/
----command_handler.py         # Handles the commands(Eg. Add, Donate)
----input_processor.py         # Parses and processes input commands
----report_generator.py        # Generates summary reports to print
----model/
-------- donor.py               # Donor class
--------campaign.py            # Campaign class
----utils/
--------constant.py            # Constants for commands/params
--------error_definition.py    # Custom error classes
--------utils.py               # util functions
----tests/
--------test_command_handler.py # All unit tests
----input.txt                  # Example input file copied from the requirement
----gfm-recurring              # entry point of the program
----README.MD                  # This documentation
```

## Usage

### 1. Command Line

Run the program and provide input via a file or standard input.

**From a file:**

```sh
python3 gfm-recurring input.txt
```

or

```sh
./gfm-recurring input.txt
```

**From standard input:**

```sh
python3 gfm-recurring
# enter commands, one per line, and press Ctrl+D to end input
```

or

```sh
./gfm-recurring
# enter commands, one per line, and press Ctrl+D to end input
```

### 2. Input Format

- Add a donor:
  `Add Donor <DonorName> $<Limit>`
- Add a campaign:
  `Add Campaign <CampaignName>`
- Donate:
  `Donate <DonorName> <CampaignName> $<Amount>`

**Example:**

```
Add Donor Greg $1000
Add Donor Janine $100
Add Campaign SaveTheDogs
Add Campaign HelpTheKids
Donate Greg SaveTheDogs $100
Donate Greg HelpTheKids $150
Donate Janine SaveTheDogs $30
```

### 3. Output

After processing, a summary report is printed, showing each donors total and average donations, and each campaigns total collection.

## Running Tests

Unit tests are saved in the `tests/` directory. Run the test using the following commands:

```sh
python3 -m unittest tests/test_command_handler.py
```

## Error Handling

Custom errors are raised for:

- Invalid commands or parameters
- Missing required parameters
- Donations exceeding donor limits

## Coding Language Requirements

- Python 3.7+
