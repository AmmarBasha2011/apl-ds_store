"""مولّد تلقائياً — مكتبة ds_store لـ APL.

مكتبة ds_store للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ds_store، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DS_STORE_FUNCS = {
    "دس_ستور_بودي_الوكاتور": "ds_store.buddy.Allocator",
    "دس_ستور_بودي_الوكاتور_أغلق": "ds_store.buddy.Allocator.close",
    "دس_ستور_بودي_الوكاتور_افتح": "ds_store.buddy.Allocator.open",
    "دس_ستور_بودي_الوكاتور_اقرأ": "ds_store.buddy.Allocator.read",
    "دس_ستور_بودي_الوكاتور_اكتب": "ds_store.buddy.Allocator.write",
    "دس_ستور_بودي_الوكاتور_الوكات": "ds_store.buddy.Allocator.allocate",
    "دس_ستور_بودي_الوكاتور_جلب_بلوك": "ds_store.buddy.Allocator.get_block",
    "دس_ستور_بودي_الوكاتور_ريليس": "ds_store.buddy.Allocator.release",
    "دس_ستور_بودي_الوكاتور_فلوش": "ds_store.buddy.Allocator.flush",
    "دس_ستور_بودي_الوكاتور_مفاتيح": "ds_store.buddy.Allocator.keys",
    "دس_ستور_بودي_الوكاتور_يتيركيس": "ds_store.buddy.Allocator.iterkeys",
    "دس_ستور_بودي_بلوك": "ds_store.buddy.Block",
    "دس_ستور_بودي_بلوك_أدرج": "ds_store.buddy.Block.insert",
    "دس_ستور_بودي_بلوك_أغلق": "ds_store.buddy.Block.close",
    "دس_ستور_بودي_بلوك_ابحث": "ds_store.buddy.Block.seek",
    "دس_ستور_بودي_بلوك_احذف": "ds_store.buddy.Block.delete",
    "دس_ستور_بودي_بلوك_اقرأ": "ds_store.buddy.Block.read",
    "دس_ستور_بودي_بلوك_اكتب": "ds_store.buddy.Block.write",
    "دس_ستور_بودي_بلوك_تيل": "ds_store.buddy.Block.tell",
    "دس_ستور_بودي_بلوك_زيرو_فيل": "ds_store.buddy.Block.zero_fill",
    "دس_ستور_بودي_بلوك_فلوش": "ds_store.buddy.Block.flush",
    "دس_ستور_بودي_بلوك_ينفاليدات": "ds_store.buddy.Block.invalidate",
    "دس_ستور_بودي_بودي_خطأ": "ds_store.buddy.BuddyError",
    "دس_ستور_ستور_DS_ستور": "ds_store.store.DSStore",
    "دس_ستور_ستور_DS_ستور_أدرج": "ds_store.store.DSStore.insert",
    "دس_ستور_ستور_DS_ستور_أغلق": "ds_store.store.DSStore.close",
    "دس_ستور_ستور_DS_ستور_احذف": "ds_store.store.DSStore.delete",
    "دس_ستور_ستور_DS_ستور_افتح": "ds_store.store.DSStore.open",
    "دس_ستور_ستور_DS_ستور_جد": "ds_store.store.DSStore.find",
    "دس_ستور_ستور_DS_ستور_فلوش": "ds_store.store.DSStore.flush",
    "دس_ستور_ستور_DS_ستور_ينتري": "ds_store.store.DSStoreEntry",
    "دس_ستور_ستور_DS_ستور_ينتري_اقرأ": "ds_store.store.DSStoreEntry.read",
    "دس_ستور_ستور_DS_ستور_ينتري_اكتب": "ds_store.store.DSStoreEntry.write",
    "دس_ستور_ستور_DS_ستور_ينتري_بيت_طول": "ds_store.store.DSStoreEntry.byte_length",
    "دس_ستور_ستور_I_لوك_كوديك": "ds_store.store.ILocCodec",
    "دس_ستور_ستور_I_لوك_كوديك_ديكود": "ds_store.store.ILocCodec.decode",
    "دس_ستور_ستور_I_لوك_كوديك_ينكود": "ds_store.store.ILocCodec.encode",
    "دس_ستور_ستور_بليست_كوديك": "ds_store.store.PlistCodec",
    "دس_ستور_ستور_بليست_كوديك_ديكود": "ds_store.store.PlistCodec.decode",
    "دس_ستور_ستور_بليست_كوديك_ينكود": "ds_store.store.PlistCodec.encode",
    "دس_ستور_ستور_بوكمارك_كوديك": "ds_store.store.BookmarkCodec",
    "دس_ستور_ستور_بوكمارك_كوديك_ديكود": "ds_store.store.BookmarkCodec.decode",
    "دس_ستور_ستور_بوكمارك_كوديك_ينكود": "ds_store.store.BookmarkCodec.encode",
}

DS_STORE_CONSTS = {
}

IMPORT_MODULES = ['ds_store', 'ds_store.buddy', 'ds_store.store']
IMPORT_CHECK = r"(?<![\w.])(?:ds_store)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DS_STORE_HELP = [
    "# ds_store - مكتبة ds_store للغة APL",
]

_DS_STORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ds_store_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DS_STORE_CONSTS:
        return DS_STORE_CONSTS[word]
    if word in DS_STORE_FUNCS:
        return DS_STORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DS_STORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DS_STORE_TOKEN.sub(_ds_store_replace, text)
