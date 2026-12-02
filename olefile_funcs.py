"""مولّد تلقائياً — مكتبة olefile لـ APL.

ملفات OLE.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية olefile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OLEFILE_FUNCS = {
    "أوليفايل_وليفيل_جلب_لوجير": "olefile.olefile.get_logger",
    "أوليفايل_وليفيل_فيليتيم_2_تاريخ_ووقت": "olefile.olefile.filetime2datetime",
    "أوليفايل_وليفيل_مين": "olefile.olefile.main",
    "أوليفايل_وليفيل_نوت_ول_ملف_خطأ": "olefile.olefile.NotOleFileError",
    "أوليفايل_وليفيل_ول_تدفق": "olefile.olefile.OleStream",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري": "olefile.olefile.OleDirectoryEntry",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_ألحق_كيدس": "olefile.olefile.OleDirectoryEntry.append_kids",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_بويلد_ستوراج_تري": "olefile.olefile.OleDirectoryEntry.build_storage_tree",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_بويلد_سيكت_سلسلة": "olefile.olefile.OleDirectoryEntry.build_sect_chain",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_جيتكتيم": "olefile.olefile.OleDirectoryEntry.getctime",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_جيتمتيم": "olefile.olefile.OleDirectoryEntry.getmtime",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_فرّغ": "olefile.olefile.OleDirectoryEntry.dump",
    "أوليفايل_وليفيل_ول_ملف_IO": "olefile.olefile.OleFileIO",
    "أوليفايل_وليفيل_ول_ملف_IO_أغلق": "olefile.olefile.OleFileIO.close",
    "أوليفايل_وليفيل_ول_ملف_IO_افتح": "olefile.olefile.OleFileIO.open",
    "أوليفايل_وليفيل_ول_ملف_IO_اكتب_تدفق": "olefile.olefile.OleFileIO.write_stream",
    "أوليفايل_وليفيل_ول_ملف_IO_اكتب_سيكت": "olefile.olefile.OleFileIO.write_sect",
    "أوليفايل_وليفيل_ول_ملف_IO_جلب_حجم": "olefile.olefile.OleFileIO.get_size",
    "أوليفايل_وليفيل_ول_ملف_IO_جلب_روتينتري_اسم": "olefile.olefile.OleFileIO.get_rootentry_name",
    "أوليفايل_وليفيل_ول_ملف_IO_جلب_ميتاداتا": "olefile.olefile.OleFileIO.get_metadata",
    "أوليفايل_وليفيل_ول_ملف_IO_جلب_نوع": "olefile.olefile.OleFileIO.get_type",
    "أوليفايل_وليفيل_ول_ملف_IO_جلب_وسيرديفينيد_بروبيرتيس": "olefile.olefile.OleFileIO.get_userdefined_properties",
    "أوليفايل_وليفيل_ول_ملف_IO_جيتبروبيرتيس": "olefile.olefile.OleFileIO.getproperties",
    "أوليفايل_وليفيل_ول_ملف_IO_جيتسيكت": "olefile.olefile.OleFileIO.getsect",
    "أوليفايل_وليفيل_ول_ملف_IO_جيتكتيم": "olefile.olefile.OleFileIO.getctime",
    "أوليفايل_وليفيل_ول_ملف_IO_جيتكلسيد": "olefile.olefile.OleFileIO.getclsid",
    "أوليفايل_وليفيل_ول_ملف_IO_جيتمتيم": "olefile.olefile.OleFileIO.getmtime",
    "أوليفايل_وليفيل_ول_ملف_IO_دومبديريكتوري": "olefile.olefile.OleFileIO.dumpdirectory",
    "أوليفايل_وليفيل_ول_ملف_IO_دومبسيكت": "olefile.olefile.OleFileIO.dumpsect",
    "أوليفايل_وليفيل_ول_ملف_IO_دومبفات": "olefile.olefile.OleFileIO.dumpfat",
    "أوليفايل_وليفيل_ول_ملف_IO_سيكت_2_اري": "olefile.olefile.OleFileIO.sect2array",
    "أوليفايل_وليفيل_ول_ملف_IO_لودفات": "olefile.olefile.OleFileIO.loadfat",
    "أوليفايل_وليفيل_ول_ملف_IO_لودفات_سيكت": "olefile.olefile.OleFileIO.loadfat_sect",
    "أوليفايل_وليفيل_ول_ملف_IO_لودمينيفات": "olefile.olefile.OleFileIO.loadminifat",
    "أوليفايل_وليفيل_ول_ملف_IO_لوديريكتوري": "olefile.olefile.OleFileIO.loaddirectory",
    "أوليفايل_وليفيل_ول_ملف_IO_ليستدير": "olefile.olefile.OleFileIO.listdir",
    "أوليفايل_وليفيل_ول_ملف_IO_نوت_كلوسيد": "olefile.olefile.OleFileIONotClosed",
    "أوليفايل_وليفيل_ول_ملف_IO_وبينستريم": "olefile.olefile.OleFileIO.openstream",
    "أوليفايل_وليفيل_ول_ملف_IO_يكسيستس": "olefile.olefile.OleFileIO.exists",
    "أوليفايل_وليفيل_ول_ملف_خطأ": "olefile.olefile.OleFileError",
    "أوليفايل_وليفيل_ول_ميتاداتا": "olefile.olefile.OleMetadata",
    "أوليفايل_وليفيل_ول_ميتاداتا_بارس_بروبيرتيس": "olefile.olefile.OleMetadata.parse_properties",
    "أوليفايل_وليفيل_ول_ميتاداتا_فرّغ": "olefile.olefile.OleMetadata.dump",
    "أوليفايل_وليفيل_ي_16": "olefile.olefile.i16",
    "أوليفايل_وليفيل_ي_32": "olefile.olefile.i32",
    "أوليفايل_وليفيل_ي_8": "olefile.olefile.i8",
    "أوليفايل_وليفيل_يس_ول_ملف": "olefile.olefile.isOleFile",
    "أوليفايل_وليفيل_ينابل_تسجيل": "olefile.olefile.enable_logging",
}

OLEFILE_CONSTS = {
    "أوليفايل_MAGIC": "olefile.MAGIC",
    "أوليفايل_STGTY_EMPTY": "olefile.STGTY_EMPTY",
    "أوليفايل_STGTY_ROOT": "olefile.STGTY_ROOT",
    "أوليفايل_STGTY_بروبيرتي": "olefile.STGTY_PROPERTY",
    "أوليفايل_STGTY_تدفق": "olefile.STGTY_STREAM",
    "أوليفايل_STGTY_ستوراج": "olefile.STGTY_STORAGE",
    "أوليفايل_STGTY_لوكبيتيس": "olefile.STGTY_LOCKBYTES",
    "أوليفايل_WORD_CLSID": "olefile.WORD_CLSID",
    "أوليفايل_ديفسيكت": "olefile.DIFSECT",
    "أوليفايل_ديفيكت_FATAL": "olefile.DEFECT_FATAL",
    "أوليفايل_ديفيكت_بوتينتيال": "olefile.DEFECT_POTENTIAL",
    "أوليفايل_ديفيكت_ونسور": "olefile.DEFECT_UNSURE",
    "أوليفايل_ديفيكت_ينكوريكت": "olefile.DEFECT_INCORRECT",
    "أوليفايل_فاتسيكت": "olefile.FATSECT",
    "أوليفايل_فريسيكت": "olefile.FREESECT",
    "أوليفايل_ماكسريجسيد": "olefile.MAXREGSID",
    "أوليفايل_ماكسريجسيكت": "olefile.MAXREGSECT",
    "أوليفايل_مينيمال_وليفيل_SIZE": "olefile.MINIMAL_OLEFILE_SIZE",
    "أوليفايل_نوستريم": "olefile.NOSTREAM",
    "أوليفايل_وليفيل_MAGIC": "olefile.olefile.MAGIC",
    "أوليفايل_وليفيل_STGTY_EMPTY": "olefile.olefile.STGTY_EMPTY",
    "أوليفايل_وليفيل_STGTY_ROOT": "olefile.olefile.STGTY_ROOT",
    "أوليفايل_وليفيل_STGTY_بروبيرتي": "olefile.olefile.STGTY_PROPERTY",
    "أوليفايل_وليفيل_STGTY_تدفق": "olefile.olefile.STGTY_STREAM",
    "أوليفايل_وليفيل_STGTY_ستوراج": "olefile.olefile.STGTY_STORAGE",
    "أوليفايل_وليفيل_STGTY_لوكبيتيس": "olefile.olefile.STGTY_LOCKBYTES",
    "أوليفايل_وليفيل_VT_BLOB": "olefile.olefile.VT_BLOB",
    "أوليفايل_وليفيل_VT_BLOB_وبجيكت": "olefile.olefile.VT_BLOB_OBJECT",
    "أوليفايل_وليفيل_VT_BOOL": "olefile.olefile.VT_BOOL",
    "أوليفايل_وليفيل_VT_BSTR": "olefile.olefile.VT_BSTR",
    "أوليفايل_وليفيل_VT_CF": "olefile.olefile.VT_CF",
    "أوليفايل_وليفيل_VT_CLSID": "olefile.olefile.VT_CLSID",
    "أوليفايل_وليفيل_VT_CY": "olefile.olefile.VT_CY",
    "أوليفايل_وليفيل_VT_DATE": "olefile.olefile.VT_DATE",
    "أوليفايل_وليفيل_VT_EMPTY": "olefile.olefile.VT_EMPTY",
    "أوليفايل_وليفيل_VT_ERROR": "olefile.olefile.VT_ERROR",
    "أوليفايل_وليفيل_VT_I1": "olefile.olefile.VT_I1",
    "أوليفايل_وليفيل_VT_I2": "olefile.olefile.VT_I2",
    "أوليفايل_وليفيل_VT_I4": "olefile.olefile.VT_I4",
    "أوليفايل_وليفيل_VT_I8": "olefile.olefile.VT_I8",
    "أوليفايل_وليفيل_VT_INT": "olefile.olefile.VT_INT",
    "أوليفايل_وليفيل_VT_LPSTR": "olefile.olefile.VT_LPSTR",
    "أوليفايل_وليفيل_VT_NULL": "olefile.olefile.VT_NULL",
    "أوليفايل_وليفيل_VT_PTR": "olefile.olefile.VT_PTR",
    "أوليفايل_وليفيل_VT_R4": "olefile.olefile.VT_R4",
    "أوليفايل_وليفيل_VT_R8": "olefile.olefile.VT_R8",
    "أوليفايل_وليفيل_VT_UI1": "olefile.olefile.VT_UI1",
    "أوليفايل_وليفيل_VT_UI2": "olefile.olefile.VT_UI2",
    "أوليفايل_وليفيل_VT_UI4": "olefile.olefile.VT_UI4",
    "أوليفايل_وليفيل_VT_UI8": "olefile.olefile.VT_UI8",
    "أوليفايل_وليفيل_VT_UINT": "olefile.olefile.VT_UINT",
    "أوليفايل_وليفيل_VT_VOID": "olefile.olefile.VT_VOID",
    "أوليفايل_وليفيل_VT_تدفق": "olefile.olefile.VT_STREAM",
    "أوليفايل_وليفيل_VT_ديسباتش": "olefile.olefile.VT_DISPATCH",
    "أوليفايل_وليفيل_VT_ديسيمال": "olefile.olefile.VT_DECIMAL",
    "أوليفايل_وليفيل_VT_سافيري": "olefile.olefile.VT_SAFEARRAY",
    "أوليفايل_وليفيل_VT_ستريميد_وبجيكت": "olefile.olefile.VT_STREAMED_OBJECT",
    "أوليفايل_وليفيل_VT_ستوراج": "olefile.olefile.VT_STORAGE",
    "أوليفايل_وليفيل_VT_ستوريد_وبجيكت": "olefile.olefile.VT_STORED_OBJECT",
    "أوليفايل_وليفيل_VT_فاريانت": "olefile.olefile.VT_VARIANT",
    "أوليفايل_وليفيل_VT_فيكتور": "olefile.olefile.VT_VECTOR",
    "أوليفايل_وليفيل_VT_فيليتيم": "olefile.olefile.VT_FILETIME",
    "أوليفايل_وليفيل_VT_كاري": "olefile.olefile.VT_CARRAY",
    "أوليفايل_وليفيل_VT_لبوستر": "olefile.olefile.VT_LPWSTR",
    "أوليفايل_وليفيل_VT_هريسولت": "olefile.olefile.VT_HRESULT",
    "أوليفايل_وليفيل_VT_وسيرديفينيد": "olefile.olefile.VT_USERDEFINED",
    "أوليفايل_وليفيل_VT_ونكنون": "olefile.olefile.VT_UNKNOWN",
    "أوليفايل_وليفيل_WORD_CLSID": "olefile.olefile.WORD_CLSID",
    "أوليفايل_وليفيل_ديفسيكت": "olefile.olefile.DIFSECT",
    "أوليفايل_وليفيل_ديفيكت_FATAL": "olefile.olefile.DEFECT_FATAL",
    "أوليفايل_وليفيل_ديفيكت_بوتينتيال": "olefile.olefile.DEFECT_POTENTIAL",
    "أوليفايل_وليفيل_ديفيكت_ونسور": "olefile.olefile.DEFECT_UNSURE",
    "أوليفايل_وليفيل_ديفيكت_ينكوريكت": "olefile.olefile.DEFECT_INCORRECT",
    "أوليفايل_وليفيل_فاتسيكت": "olefile.olefile.FATSECT",
    "أوليفايل_وليفيل_فريسيكت": "olefile.olefile.FREESECT",
    "أوليفايل_وليفيل_ماكسريجسيد": "olefile.olefile.MAXREGSID",
    "أوليفايل_وليفيل_ماكسريجسيكت": "olefile.olefile.MAXREGSECT",
    "أوليفايل_وليفيل_مينيمال_وليفيل_SIZE": "olefile.olefile.MINIMAL_OLEFILE_SIZE",
    "أوليفايل_وليفيل_نوستريم": "olefile.olefile.NOSTREAM",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_ديرينتري_SIZE": "olefile.olefile.OleDirectoryEntry.DIRENTRY_SIZE",
    "أوليفايل_وليفيل_ول_ديريكتوري_ينتري_ستروكت_ديرينتري": "olefile.olefile.OleDirectoryEntry.STRUCT_DIRENTRY",
    "أوليفايل_وليفيل_ونكنون_SIZE": "olefile.olefile.UNKNOWN_SIZE",
    "أوليفايل_وليفيل_وينت32": "olefile.olefile.UINT32",
    "أوليفايل_وليفيل_يندوفتشين": "olefile.olefile.ENDOFCHAIN",
    "أوليفايل_ونكنون_SIZE": "olefile.UNKNOWN_SIZE",
    "أوليفايل_يندوفتشين": "olefile.ENDOFCHAIN",
}

IMPORT_MODULES = ['olefile', 'olefile.olefile']
IMPORT_CHECK = r"(?<![\w.])(?:olefile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OLEFILE_HELP = [
    "# olefile - ملفات OLE",
]

_OLEFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _olefile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OLEFILE_CONSTS:
        return OLEFILE_CONSTS[word]
    if word in OLEFILE_FUNCS:
        return OLEFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OLEFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OLEFILE_TOKEN.sub(_olefile_replace, text)
