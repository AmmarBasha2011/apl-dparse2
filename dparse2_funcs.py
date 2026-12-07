"""مولّد تلقائياً — مكتبة dparse2 لـ APL.

مكتبة dparse2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dparse2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DPARSE2_FUNCS = {
    "دبارس_2_بارسير_بارس": "dparse2.parser.parse",
    "دبارس_2_بارسير_بارس_ريكويريمينت_سطر": "dparse2.parser.parse_requirement_line",
    "دبارس_2_بارسير_بارسير": "dparse2.parser.Parser",
    "دبارس_2_بارسير_بيبفيل_بارسير": "dparse2.parser.PipfileParser",
    "دبارس_2_بارسير_بيبفيل_بارسير_بارس": "dparse2.parser.PipfileParser.parse",
    "دبارس_2_بارسير_بيبفيل_قفل_بارسير": "dparse2.parser.PipfileLockParser",
    "دبارس_2_بارسير_بيبفيل_قفل_بارسير_بارس": "dparse2.parser.PipfileLockParser.parse",
    "دبارس_2_بارسير_توكس_INI_بارسير": "dparse2.parser.ToxINIParser",
    "دبارس_2_بارسير_توكس_INI_بارسير_بارس": "dparse2.parser.ToxINIParser.parse",
    "دبارس_2_بارسير_سيتوب_كفج_بارسير": "dparse2.parser.SetupCfgParser",
    "دبارس_2_بارسير_سيتوب_كفج_بارسير_بارس": "dparse2.parser.SetupCfgParser.parse",
    "دبارس_2_بارسير_سيتوبتولس_بارس_ريكويريمينتس_باكبورت": "dparse2.parser.setuptools_parse_requirements_backport",
    "دبارس_2_بارسير_كوندا_YML_بارسير": "dparse2.parser.CondaYMLParser",
    "دبارس_2_بارسير_كوندا_YML_بارسير_بارس": "dparse2.parser.CondaYMLParser.parse",
    "دبارس_2_ديبيندينسيس_ديبيندينسي": "dparse2.dependencies.Dependency",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_ديسيرياليز": "dparse2.dependencies.Dependency.deserialize",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_سيرياليز": "dparse2.dependencies.Dependency.serialize",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_ملف": "dparse2.dependencies.DependencyFile",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_ملف_بارس": "dparse2.dependencies.DependencyFile.parse",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_ملف_جسون": "dparse2.dependencies.DependencyFile.json",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_ملف_ديسيرياليز": "dparse2.dependencies.DependencyFile.deserialize",
    "دبارس_2_ديبيندينسيس_ديبيندينسي_ملف_سيرياليز": "dparse2.dependencies.DependencyFile.serialize",
    "دبارس_2_ديبيندينسيس_ونكنون_ديبيندينسي_ملف_خطأ": "dparse2.dependencies.UnknownDependencyFileError",
}

DPARSE2_CONSTS = {
}

IMPORT_MODULES = ['dparse2', 'dparse2.dependencies', 'dparse2.parser']
IMPORT_CHECK = r"(?<![\w.])(?:dparse2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DPARSE2_HELP = [
    "# dparse2 - مكتبة dparse2 للغة APL",
]

_DPARSE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dparse2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DPARSE2_CONSTS:
        return DPARSE2_CONSTS[word]
    if word in DPARSE2_FUNCS:
        return DPARSE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DPARSE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DPARSE2_TOKEN.sub(_dparse2_replace, text)
