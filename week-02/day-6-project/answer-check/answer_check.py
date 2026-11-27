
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

def normalize_letters(text: str) -> str:
    """Arabic letter forms to Persian"""
    text = text.replace("\u064a", "\u06cc").replace("\u0649", "\u06cc")  
    text = text.replace("\u0643", "\u06a9")  
    text = text.replace("\u0629", "\u0647")  
    text = text.replace("\u0623", "\u0627").replace("\u0625", "\u0627")  

    result = ""
    for ch in text:
        if ch not in REMOVE:
            result += ch
    return result

def squeeze_spaces(text: str) -> str:
    """Half-spaces become one spaces."""
    text = text.replace("\u200c", " ")
    return " ".join(text.split())

def normalize(text: str) -> str:
    """One standard form: digits, letters, spaces, with lower case."""
    text = normalize_digits(text)
    text = normalize_letters(text)
    text = squeeze_spaces(text)
    return text.lower()

