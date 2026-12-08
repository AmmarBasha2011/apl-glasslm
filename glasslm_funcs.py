"""مولّد تلقائياً — مكتبة glasslm لـ APL.

مكتبة glasslm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية glasslm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GLASSLM_FUNCS = {
    "جلاسلم_أنواع_ماسك_نتيجة": "glasslm.types.MaskResult",
    "جلاسلم_أنواع_ماسكيد_عنصر": "glasslm.types.MaskedItem",
    "جلاسلم_ماسكير_اوتو_ماسك": "glasslm.masker.auto_mask",
    "جلاسلم_ماسكير_ماسك": "glasslm.masker.mask",
    "جلاسلم_ماسكير_ونماسك": "glasslm.masker.unmask",
}

GLASSLM_CONSTS = {
}

IMPORT_MODULES = ['glasslm', 'glasslm.masker', 'glasslm.types']
IMPORT_CHECK = r"(?<![\w.])(?:glasslm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GLASSLM_HELP = [
    "# glasslm - مكتبة glasslm للغة APL",
]

_GLASSLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _glasslm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GLASSLM_CONSTS:
        return GLASSLM_CONSTS[word]
    if word in GLASSLM_FUNCS:
        return GLASSLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GLASSLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GLASSLM_TOKEN.sub(_glasslm_replace, text)
