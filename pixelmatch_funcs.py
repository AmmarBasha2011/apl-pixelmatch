"""مولّد تلقائياً — مكتبة pixelmatch لـ APL.

مكتبة pixelmatch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pixelmatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIXELMATCH_FUNCS = {
    "بيكسيلماتش_كور_بيكسيلماتش": "pixelmatch.core.pixelmatch",
    "بيكسيلماتش_كونتريب_PIL_بيكسيلماتش": "pixelmatch.contrib.PIL.pixelmatch",
    "بيكسيلماتش_وتيلس_انتيالياسيد": "pixelmatch.utils.antialiased",
    "بيكسيلماتش_وتيلس_بليند": "pixelmatch.utils.blend",
    "بيكسيلماتش_وتيلس_بليند_RGB": "pixelmatch.utils.blendRGB",
    "بيكسيلماتش_وتيلس_دراو_بيكسيل": "pixelmatch.utils.draw_pixel",
    "بيكسيلماتش_وتيلس_دراو_جري_بيكسيل": "pixelmatch.utils.draw_gray_pixel",
    "بيكسيلماتش_وتيلس_رجب_2_ق": "pixelmatch.utils.rgb2q",
    "بيكسيلماتش_وتيلس_رجب_2_ي": "pixelmatch.utils.rgb2i",
    "بيكسيلماتش_وتيلس_رجب_2_ي_2": "pixelmatch.utils.rgb2y",
    "بيكسيلماتش_وتيلس_كولور_فرق": "pixelmatch.utils.color_delta",
    "بيكسيلماتش_وتيلس_يملك_كثير_سيبلينجس": "pixelmatch.utils.has_many_siblings",
}

PIXELMATCH_CONSTS = {
}

IMPORT_MODULES = ['pixelmatch', 'pixelmatch.contrib.PIL', 'pixelmatch.core', 'pixelmatch.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pixelmatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIXELMATCH_HELP = [
    "# pixelmatch - مكتبة pixelmatch للغة APL",
]

_PIXELMATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pixelmatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIXELMATCH_CONSTS:
        return PIXELMATCH_CONSTS[word]
    if word in PIXELMATCH_FUNCS:
        return PIXELMATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIXELMATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIXELMATCH_TOKEN.sub(_pixelmatch_replace, text)
