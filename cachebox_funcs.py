"""مولّد تلقائياً — مكتبة cachebox لـ APL.

مكتبة cachebox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cachebox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CACHEBOX_FUNCS = {
    "كاتشيبوكس_وتيلس_امسح_مخزّن_ذاكرة_مؤقتة": "cachebox.utils.clear_cached_cache",
    "كاتشيبوكس_وتيلس_بوستبروسيس_انسخ": "cachebox.utils.postprocess_copy",
    "كاتشيبوكس_وتيلس_بوستبروسيس_انسخ_موتابليس": "cachebox.utils.postprocess_copy_mutables",
    "كاتشيبوكس_وتيلس_بوستبروسيس_ديبكوبي": "cachebox.utils.postprocess_deepcopy",
    "كاتشيبوكس_وتيلس_بوستبروسيس_ديبكوبي_موتابليس": "cachebox.utils.postprocess_deepcopy_mutables",
    "كاتشيبوكس_وتيلس_جلب_مخزّن_ذاكرة_مؤقتة": "cachebox.utils.get_cached_cache",
    "كاتشيبوكس_وتيلس_جلب_مخزّن_ذاكرة_مؤقتة_معلومات": "cachebox.utils.get_cached_cache_info",
    "كاتشيبوكس_وتيلس_جلب_مخزّن_رد_نداء": "cachebox.utils.get_cached_callback",
    "كاتشيبوكس_وتيلس_فروزين": "cachebox.utils.Frozen",
    "كاتشيبوكس_وتيلس_فروزين_أدرج": "cachebox.utils.Frozen.insert",
    "كاتشيبوكس_وتيلس_فروزين_اسحب": "cachebox.utils.Frozen.pop",
    "كاتشيبوكس_وتيلس_فروزين_اسحب_عنصراً": "cachebox.utils.Frozen.popitem",
    "كاتشيبوكس_وتيلس_فروزين_امسح": "cachebox.utils.Frozen.clear",
    "كاتشيبوكس_وتيلس_فروزين_انسخ": "cachebox.utils.Frozen.copy",
    "كاتشيبوكس_وتيلس_فروزين_جلب": "cachebox.utils.Frozen.get",
    "كاتشيبوكس_وتيلس_فروزين_حدّث": "cachebox.utils.Frozen.update",
    "كاتشيبوكس_وتيلس_فروزين_درين": "cachebox.utils.Frozen.drain",
    "كاتشيبوكس_وتيلس_فروزين_ريمينينج_حجم": "cachebox.utils.Frozen.remaining_size",
    "كاتشيبوكس_وتيلس_فروزين_شرينك_إلى_فيت": "cachebox.utils.Frozen.shrink_to_fit",
    "كاتشيبوكس_وتيلس_فروزين_ضبط_افتراضي": "cachebox.utils.Frozen.setdefault",
    "كاتشيبوكس_وتيلس_فروزين_عناصر": "cachebox.utils.Frozen.items",
    "كاتشيبوكس_وتيلس_فروزين_قيم": "cachebox.utils.Frozen.values",
    "كاتشيبوكس_وتيلس_فروزين_كاباسيتي": "cachebox.utils.Frozen.capacity",
    "كاتشيبوكس_وتيلس_فروزين_كورينت_حجم": "cachebox.utils.Frozen.current_size",
    "كاتشيبوكس_وتيلس_فروزين_مفاتيح": "cachebox.utils.Frozen.keys",
    "كاتشيبوكس_وتيلس_فروزين_هل_فول": "cachebox.utils.Frozen.is_full",
    "كاتشيبوكس_وتيلس_فروزين_هل_يمبتي": "cachebox.utils.Frozen.is_empty",
    "كاتشيبوكس_وتيلس_فروزين_يحتوي": "cachebox.utils.Frozen.contains",
    "كاتشيبوكس_وتيلس_ماك_تيبيد_مفتاح": "cachebox.utils.make_typed_key",
    "كاتشيبوكس_وتيلس_ماك_مفتاح": "cachebox.utils.make_key",
    "كاتشيبوكس_وتيلس_ماك_هاش_مفتاح": "cachebox.utils.make_hash_key",
    "كاتشيبوكس_وتيلس_مخزّن": "cachebox.utils.cached",
    "كاتشيبوكس_وتيلس_هل_مخزّن": "cachebox.utils.is_cached",
}

CACHEBOX_CONSTS = {
    "كاتشيبوكس_EVENT_HIT": "cachebox.EVENT_HIT",
    "كاتشيبوكس_EVENT_MISS": "cachebox.EVENT_MISS",
}

IMPORT_MODULES = ['cachebox', 'cachebox.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cachebox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CACHEBOX_HELP = [
    "# cachebox - مكتبة cachebox للغة APL",
]

_CACHEBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cachebox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CACHEBOX_CONSTS:
        return CACHEBOX_CONSTS[word]
    if word in CACHEBOX_FUNCS:
        return CACHEBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CACHEBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CACHEBOX_TOKEN.sub(_cachebox_replace, text)
