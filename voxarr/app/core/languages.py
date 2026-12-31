import pycountry

def get_language_name(code: str) -> str:
    code = code.lower()

    language = (
        pycountry.languages.get(alpha_3=code)
        or pycountry.languages.get(bibliographic=code)
    )

    return language.name if language else "Unknown"