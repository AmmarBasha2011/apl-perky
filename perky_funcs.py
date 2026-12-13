"""مولّد تلقائياً — مكتبة perky لـ APL.

مكتبة perky للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية perky، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERKY_FUNCS = {
    "بيركي_بارسير": "perky.Parser",
    "بيركي_بارسير_بارس": "perky.Parser.parse",
    "بيركي_براجما_تضمين": "perky.pragma_include",
    "بيركي_حمّل": "perky.load",
    "بيركي_دومبس": "perky.dumps",
    "بيركي_سيرياليزير": "perky.Serializer",
    "بيركي_سيرياليزير_دومبس": "perky.Serializer.dumps",
    "بيركي_سيرياليزير_ريسيت": "perky.Serializer.reset",
    "بيركي_سيرياليزير_سيرياليز": "perky.Serializer.serialize",
    "بيركي_سيرياليزير_سيرياليز_تيكستبلوك": "perky.Serializer.serialize_textblock",
    "بيركي_سيرياليزير_سيرياليز_قائمة": "perky.Serializer.serialize_list",
    "بيركي_سيرياليزير_سيرياليز_قاموس": "perky.Serializer.serialize_dict",
    "بيركي_سيرياليزير_سيرياليز_قيمة": "perky.Serializer.serialize_value",
    "بيركي_سيرياليزير_سيرياليز_كوتيد_نص": "perky.Serializer.serialize_quoted_string",
    "بيركي_سيرياليزير_كوتيد_نص": "perky.Serializer.quoted_string",
    "بيركي_سيرياليزير_نيولين": "perky.Serializer.newline",
    "بيركي_فرّغ": "perky.dump",
    "بيركي_لودس": "perky.loads",
    "بيركي_وتيليتي_ريس_فورمات_خطأ_يف_خطأ": "perky.utility.raise_format_error_if_false",
    "بيركي_وتيليتي_فورمات_خطأ": "perky.utility.FormatError",
    "بيركي_وتيليتي_ميرج_ديكتس_اند_ليستس": "perky.utility.merge_dicts_and_lists",
    "بيركي_يكسبورت": "perky.export",
}

PERKY_CONSTS = {
    "بيركي_EMPTY_CURLY_براسيس": "perky.EMPTY_CURLY_BRACES",
    "بيركي_EMPTY_سكوار_براكيتس": "perky.EMPTY_SQUARE_BRACKETS",
    "بيركي_LEFT_CURLY_BRACE": "perky.LEFT_CURLY_BRACE",
    "بيركي_LEFT_سكوار_براكيت": "perky.LEFT_SQUARE_BRACKET",
    "بيركي_RIGHT_CURLY_BRACE": "perky.RIGHT_CURLY_BRACE",
    "بيركي_RIGHT_سكوار_براكيت": "perky.RIGHT_SQUARE_BRACKET",
    "بيركي_تريبل_داوبل_QUOTE": "perky.TRIPLE_DOUBLE_QUOTE",
    "بيركي_تريبل_سينجل_QUOTE": "perky.TRIPLE_SINGLE_QUOTE",
    "بيركي_داوبل_QUOTE": "perky.DOUBLE_QUOTE",
    "بيركي_رقم_SIGN": "perky.NUMBER_SIGN",
    "بيركي_سينجل_QUOTE": "perky.SINGLE_QUOTE",
    "بيركي_كومينت": "perky.COMMENT",
    "بيركي_نص": "perky.STRING",
    "بيركي_وهيتيسباك": "perky.WHITESPACE",
    "بيركي_يكوالس": "perky.EQUALS",
}

IMPORT_MODULES = ['perky', 'perky.tokenize', 'perky.transform', 'perky.utility']
IMPORT_CHECK = r"(?<![\w.])(?:perky)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERKY_HELP = [
    "# perky - مكتبة perky للغة APL",
]

_PERKY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _perky_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERKY_CONSTS:
        return PERKY_CONSTS[word]
    if word in PERKY_FUNCS:
        return PERKY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERKY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERKY_TOKEN.sub(_perky_replace, text)
