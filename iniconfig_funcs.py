"""مولّد تلقائياً — مكتبة iniconfig لـ APL.

مكتبة iniconfig للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iniconfig، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INICONFIG_FUNCS = {
    "ينيكونفيج_سيكتيون_غلاف": "iniconfig.SectionWrapper",
    "ينيكونفيج_سيكتيون_غلاف_جلب": "iniconfig.SectionWrapper.get",
    "ينيكونفيج_سيكتيون_غلاف_عناصر": "iniconfig.SectionWrapper.items",
    "ينيكونفيج_سيكتيون_غلاف_لينيوف": "iniconfig.SectionWrapper.lineof",
    "ينيكونفيج_يكسيبتيونس_بارس_خطأ": "iniconfig.exceptions.ParseError",
    "ينيكونفيج_يني_إعداد": "iniconfig.IniConfig",
    "ينيكونفيج_يني_إعداد_بارس": "iniconfig.IniConfig.parse",
    "ينيكونفيج_يني_إعداد_جلب": "iniconfig.IniConfig.get",
    "ينيكونفيج_يني_إعداد_لينيوف": "iniconfig.IniConfig.lineof",
}

INICONFIG_CONSTS = {
    "ينيكونفيج_كومينتشارس": "iniconfig.COMMENTCHARS",
}

IMPORT_MODULES = ['iniconfig', 'iniconfig.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:iniconfig)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INICONFIG_HELP = [
    "# iniconfig - مكتبة iniconfig للغة APL",
]

_INICONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iniconfig_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INICONFIG_CONSTS:
        return INICONFIG_CONSTS[word]
    if word in INICONFIG_FUNCS:
        return INICONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INICONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INICONFIG_TOKEN.sub(_iniconfig_replace, text)
