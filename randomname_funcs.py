"""مولّد تلقائياً — مكتبة randomname لـ APL.

مكتبة randomname للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية randomname، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RANDOMNAME_FUNCS = {
    "راندومنام_برينتس": "randomname.prints",
    "راندومنام_كور_افيلابل": "randomname.core.available",
    "راندومنام_كور_سافيد_قائمة": "randomname.core.SavedList",
    "راندومنام_كور_سافيد_قائمة_اتلين": "randomname.core.SavedList.atlen",
    "راندومنام_كور_سافيد_قائمة_احذف": "randomname.core.SavedList.remove",
    "راندومنام_كور_سافيد_قائمة_اقرأ": "randomname.core.SavedList.read",
    "راندومنام_كور_سافيد_قائمة_امسح": "randomname.core.SavedList.clear",
    "راندومنام_كور_سافيد_قائمة_جلب": "randomname.core.SavedList.get",
    "راندومنام_كور_سافيد_قائمة_ساف": "randomname.core.SavedList.save",
    "راندومنام_كور_سافيد_قائمة_عينة": "randomname.core.SavedList.sample",
    "راندومنام_كور_سافيد_قائمة_فرّغ": "randomname.core.SavedList.dump",
    "راندومنام_كور_سافيد_قائمة_مور": "randomname.core.SavedList.more",
    "راندومنام_مين": "randomname.main",
    "راندومنام_وتيل_أغلق_مطابقات": "randomname.util.close_matches",
    "راندومنام_وتيل_اس_فاليد_مسار": "randomname.util.as_valid_path",
    "راندومنام_وتيل_اس_مولتيبل": "randomname.util.as_multiple",
    "راندومنام_وتيل_بريفيكس": "randomname.util.prefix",
    "راندومنام_وتيل_تشوس": "randomname.util.choose",
    "راندومنام_وتيل_جد_أجزاء_من_سبيتش": "randomname.util.find_parts_of_speech",
    "راندومنام_وتيل_جلب_جراوبس_قائمة": "randomname.util.get_groups_list",
    "راندومنام_وتيل_جيتالكاتيجوريس": "randomname.util.getallcategories",
    "راندومنام_وتيل_حمّل": "randomname.util.load",
    "راندومنام_وتيل_دولياس": "randomname.util.doalias",
    "راندومنام_وتيل_ريسولف_فنام": "randomname.util.resolve_fname",
    "راندومنام_وتيل_شغّل_ويث_ضبط_عشوائي_سيد": "randomname.util.run_with_set_random_seed",
    "راندومنام_وتيل_عينة_فريد": "randomname.util.sample_unique",
    "راندومنام_وتيل_ويد": "randomname.util.uuid_",
}

RANDOMNAME_CONSTS = {
    "راندومنام_كور_سافيد_قائمة_ROOT_DIR": "randomname.core.SavedList.ROOT_DIR",
    "راندومنام_وتيل_WORD_PATH": "randomname.util.WORD_PATH",
}

IMPORT_MODULES = ['randomname', 'randomname.core', 'randomname.util']
IMPORT_CHECK = r"(?<![\w.])(?:randomname)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RANDOMNAME_HELP = [
    "# randomname - مكتبة randomname للغة APL",
]

_RANDOMNAME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _randomname_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RANDOMNAME_CONSTS:
        return RANDOMNAME_CONSTS[word]
    if word in RANDOMNAME_FUNCS:
        return RANDOMNAME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RANDOMNAME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RANDOMNAME_TOKEN.sub(_randomname_replace, text)
