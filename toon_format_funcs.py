"""مولّد تلقائياً — مكتبة toon_format لـ APL.

مكتبة toon_format للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toon_format، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOON_FORMAT_FUNCS = {
    "تون_فورمات_بيدانتيك_تون_بيدانتيك_موديل": "toon_format.pydantic.ToonPydanticModel",
    "تون_فورمات_بيدانتيك_تون_بيدانتيك_موديل_ستشيما_إلى_تون": "toon_format.pydantic.ToonPydanticModel.schema_to_toon",
    "تون_فورمات_بيدانتيك_تون_بيدانتيك_موديل_موديل_فاليدات_تون": "toon_format.pydantic.ToonPydanticModel.model_validate_toon",
    "تون_فورمات_بيدانتيك_تون_بيدانتيك_موديل_موديل_فرّغ_تون": "toon_format.pydantic.ToonPydanticModel.model_dump_toon",
    "تون_فورمات_تون_ديكود_خطأ": "toon_format.ToonDecodeError",
}

TOON_FORMAT_CONSTS = {
}

IMPORT_MODULES = ['toon_format', 'toon_format.pydantic']
IMPORT_CHECK = r"(?<![\w.])(?:toon_format)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOON_FORMAT_HELP = [
    "# toon_format - مكتبة toon_format للغة APL",
]

_TOON_FORMAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toon_format_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOON_FORMAT_CONSTS:
        return TOON_FORMAT_CONSTS[word]
    if word in TOON_FORMAT_FUNCS:
        return TOON_FORMAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOON_FORMAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOON_FORMAT_TOKEN.sub(_toon_format_replace, text)
