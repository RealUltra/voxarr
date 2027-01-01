import pycountry


def _get_language(code: str):
    code = code.lower()
    return (
        pycountry.languages.get(alpha_3=code)
        or pycountry.languages.get(bibliographic=code)
    )


def get_language_name(code: str) -> str:
    language = _get_language(code)
    return language.name if language else "Unknown"


def is_valid_language(code: str) -> bool:
    return _get_language(code) is not None
