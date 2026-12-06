"""مولّد تلقائياً — مكتبة wsaccel لـ APL.

مكتبة wsaccel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wsaccel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WSACCEL_FUNCS = {
    "وساكسيل_باتش_اوتوباهن": "wsaccel.patch_autobahn",
    "وساكسيل_باتش_وس_4_بي": "wsaccel.patch_ws4py",
    "وساكسيل_كسورماسك_كسور_ماسكير_سيمبل": "wsaccel.xormask.XorMaskerSimple",
    "وساكسيل_كسورماسك_كسور_ماسكير_سيمبل_بروسيس": "wsaccel.xormask.XorMaskerSimple.process",
    "وساكسيل_كسورماسك_كسور_ماسكير_سيمبل_بوينتير": "wsaccel.xormask.XorMaskerSimple.pointer",
    "وساكسيل_كسورماسك_كسور_ماسكير_سيمبل_ريسيت": "wsaccel.xormask.XorMaskerSimple.reset",
    "وساكسيل_كسورماسك_كسور_ماسكير_نول": "wsaccel.xormask.XorMaskerNull",
    "وساكسيل_كسورماسك_كسور_ماسكير_نول_بروسيس": "wsaccel.xormask.XorMaskerNull.process",
    "وساكسيل_كسورماسك_كسور_ماسكير_نول_بوينتير": "wsaccel.xormask.XorMaskerNull.pointer",
    "وساكسيل_كسورماسك_كسور_ماسكير_نول_ريسيت": "wsaccel.xormask.XorMaskerNull.reset",
    "وساكسيل_وتف_8_فاليداتور_وتف_8_فاليداتور": "wsaccel.utf8validator.Utf8Validator",
    "وساكسيل_وتف_8_فاليداتور_وتف_8_فاليداتور_ديكود": "wsaccel.utf8validator.Utf8Validator.decode",
    "وساكسيل_وتف_8_فاليداتور_وتف_8_فاليداتور_ريسيت": "wsaccel.utf8validator.Utf8Validator.reset",
    "وساكسيل_وتف_8_فاليداتور_وتف_8_فاليداتور_فاليدات": "wsaccel.utf8validator.Utf8Validator.validate",
}

WSACCEL_CONSTS = {
    "وساكسيل_وتف_8_فاليداتور_وتف_8_فاليداتور_UTF8_اكسيبت": "wsaccel.utf8validator.Utf8Validator.UTF8_ACCEPT",
    "وساكسيل_وتف_8_فاليداتور_وتف_8_فاليداتور_UTF8_ريجيكت": "wsaccel.utf8validator.Utf8Validator.UTF8_REJECT",
}

IMPORT_MODULES = ['wsaccel', 'wsaccel.utf8validator', 'wsaccel.xormask']
IMPORT_CHECK = r"(?<![\w.])(?:wsaccel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WSACCEL_HELP = [
    "# wsaccel - مكتبة wsaccel للغة APL",
]

_WSACCEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wsaccel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WSACCEL_CONSTS:
        return WSACCEL_CONSTS[word]
    if word in WSACCEL_FUNCS:
        return WSACCEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WSACCEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WSACCEL_TOKEN.sub(_wsaccel_replace, text)
