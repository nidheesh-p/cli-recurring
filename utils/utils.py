def parse_amount(str_amount):
    currency = "".join(ch for ch in str_amount if not ch.isdigit()
                       and ch not in {".", ",", " "})
    digits = "".join(ch for ch in str_amount if ch.isdigit())
    return currency, int(digits)
