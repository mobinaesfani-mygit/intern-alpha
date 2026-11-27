
PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
REMOVE = ("\u0640\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652")


def normalize_digits(text: str) -> str:
    """Replace Persian and Arabic digits into 0-9"""
    result = ""
    for ch in text:
        if ch in PERSIAN_DIGITS or ch in ARABIC_DIGITS:
            result += str(int(ch))
        else:
            result += ch
    return result
 