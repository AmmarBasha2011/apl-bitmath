"""مولّد تلقائياً — مكتبة bitmath لـ APL.

مكتبة bitmath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitmath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITMATH_FUNCS = {
    "بيتماث_EB": "bitmath.EB",
    "بيتماث_GB": "bitmath.GB",
    "بيتماث_MB": "bitmath.MB",
    "بيتماث_PB": "bitmath.PB",
    "بيتماث_TB": "bitmath.TB",
    "بيتماث_YB": "bitmath.YB",
    "بيتماث_ZB": "bitmath.ZB",
    "بيتماث_ب": "bitmath.Pb",
    "بيتماث_بارس_نص": "bitmath.parse_string",
    "بيتماث_بارس_نص_ونساف": "bitmath.parse_string_unsafe",
    "بيتماث_بي_B": "bitmath.PiB",
    "بيتماث_بيب": "bitmath.Pib",
    "بيتماث_بيت": "bitmath.Bit",
    "بيتماث_بيت_2": "bitmath.Byte",
    "بيتماث_بيتماث": "bitmath.Bitmath",
    "بيتماث_بيتماث_إلى_EB": "bitmath.Bitmath.to_EB",
    "بيتماث_بيتماث_إلى_GB": "bitmath.Bitmath.to_GB",
    "بيتماث_بيتماث_إلى_MB": "bitmath.Bitmath.to_MB",
    "بيتماث_بيتماث_إلى_PB": "bitmath.Bitmath.to_PB",
    "بيتماث_بيتماث_إلى_TB": "bitmath.Bitmath.to_TB",
    "بيتماث_بيتماث_إلى_YB": "bitmath.Bitmath.to_YB",
    "بيتماث_بيتماث_إلى_ZB": "bitmath.Bitmath.to_ZB",
    "بيتماث_بيتماث_إلى_ب": "bitmath.Bitmath.to_Pb",
    "بيتماث_بيتماث_إلى_بي_B": "bitmath.Bitmath.to_PiB",
    "بيتماث_بيتماث_إلى_بيب": "bitmath.Bitmath.to_Pib",
    "بيتماث_بيتماث_إلى_بيت": "bitmath.Bitmath.to_Bit",
    "بيتماث_بيتماث_إلى_بيت_2": "bitmath.Bitmath.to_Byte",
    "بيتماث_بيتماث_إلى_تب": "bitmath.Bitmath.to_Tb",
    "بيتماث_بيتماث_إلى_تي_B": "bitmath.Bitmath.to_TiB",
    "بيتماث_بيتماث_إلى_تيب": "bitmath.Bitmath.to_Tib",
    "بيتماث_بيتماث_إلى_جب": "bitmath.Bitmath.to_Gb",
    "بيتماث_بيتماث_إلى_جي_B": "bitmath.Bitmath.to_GiB",
    "بيتماث_بيتماث_إلى_جيب": "bitmath.Bitmath.to_Gib",
    "بيتماث_بيتماث_إلى_زب": "bitmath.Bitmath.to_Zb",
    "بيتماث_بيتماث_إلى_زي_B": "bitmath.Bitmath.to_ZiB",
    "بيتماث_بيتماث_إلى_زيب": "bitmath.Bitmath.to_Zib",
    "بيتماث_بيتماث_إلى_ك_B": "bitmath.Bitmath.to_kB",
    "بيتماث_بيتماث_إلى_كب": "bitmath.Bitmath.to_kb",
    "بيتماث_بيتماث_إلى_كي_B": "bitmath.Bitmath.to_KiB",
    "بيتماث_بيتماث_إلى_كيب": "bitmath.Bitmath.to_Kib",
    "بيتماث_بيتماث_إلى_مب": "bitmath.Bitmath.to_Mb",
    "بيتماث_بيتماث_إلى_مي_B": "bitmath.Bitmath.to_MiB",
    "بيتماث_بيتماث_إلى_ميب": "bitmath.Bitmath.to_Mib",
    "بيتماث_بيتماث_إلى_ي_B": "bitmath.Bitmath.to_EiB",
    "بيتماث_بيتماث_إلى_ي_B_2": "bitmath.Bitmath.to_YiB",
    "بيتماث_بيتماث_إلى_يب": "bitmath.Bitmath.to_Eb",
    "بيتماث_بيتماث_إلى_يب_2": "bitmath.Bitmath.to_Eib",
    "بيتماث_بيتماث_إلى_يب_3": "bitmath.Bitmath.to_Yb",
    "بيتماث_بيتماث_إلى_يب_4": "bitmath.Bitmath.to_Yib",
    "بيتماث_بيتماث_بيست_بريفيكس": "bitmath.Bitmath.best_prefix",
    "بيتماث_بيتماث_فروم_وثير": "bitmath.Bitmath.from_other",
    "بيتماث_بيتماث_فورمات": "bitmath.Bitmath.format",
    "بيتماث_بيست_بريفيكس": "bitmath.best_prefix",
    "بيتماث_تب": "bitmath.Tb",
    "بيتماث_تي_B": "bitmath.TiB",
    "بيتماث_تيب": "bitmath.Tib",
    "بيتماث_جب": "bitmath.Gb",
    "بيتماث_جي_B": "bitmath.GiB",
    "بيتماث_جيب": "bitmath.Gib",
    "بيتماث_جيتسيز": "bitmath.getsize",
    "بيتماث_زب": "bitmath.Zb",
    "بيتماث_زي_B": "bitmath.ZiB",
    "بيتماث_زيب": "bitmath.Zib",
    "بيتماث_فورمات": "bitmath.format",
    "بيتماث_ك_B": "bitmath.kB",
    "بيتماث_كاباسيتي": "bitmath.Capacity",
    "بيتماث_كابيتاليز_أول": "bitmath.capitalize_first",
    "بيتماث_كب": "bitmath.kb",
    "بيتماث_كلي_سكريبت": "bitmath.cli_script",
    "بيتماث_كلي_سكريبت_مين": "bitmath.cli_script_main",
    "بيتماث_كويري_ديفيك_كاباسيتي": "bitmath.query_device_capacity",
    "بيتماث_كويري_كاباسيتي": "bitmath.query_capacity",
    "بيتماث_كي_B": "bitmath.KiB",
    "بيتماث_كيب": "bitmath.Kib",
    "بيتماث_ليستدير": "bitmath.listdir",
    "بيتماث_مب": "bitmath.Mb",
    "بيتماث_مجموع": "bitmath.sum",
    "بيتماث_مي_B": "bitmath.MiB",
    "بيتماث_ميب": "bitmath.Mib",
    "بيتماث_ي_B": "bitmath.EiB",
    "بيتماث_ي_B_2": "bitmath.YiB",
    "بيتماث_يب": "bitmath.Eb",
    "بيتماث_يب_2": "bitmath.Eib",
    "بيتماث_يب_3": "bitmath.Yb",
    "بيتماث_يب_4": "bitmath.Yib",
}

BITMATH_CONSTS = {
    "بيتماث_NIST": "bitmath.NIST",
    "بيتماث_SI": "bitmath.SI",
}

IMPORT_MODULES = ['bitmath']
IMPORT_CHECK = r"(?<![\w.])(?:bitmath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITMATH_HELP = [
    "# bitmath - مكتبة bitmath للغة APL",
]

_BITMATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitmath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITMATH_CONSTS:
        return BITMATH_CONSTS[word]
    if word in BITMATH_FUNCS:
        return BITMATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITMATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITMATH_TOKEN.sub(_bitmath_replace, text)
