"""مولّد تلقائياً — مكتبة numpydoc لـ APL.

مكتبة numpydoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numpydoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMPYDOC_FUNCS = {
    "نومبيدوك_دوكسكراب_باراميتير": "numpydoc.docscrape.Parameter",
    "نومبيدوك_دوكسكراب_بارس_خطأ": "numpydoc.docscrape.ParseError",
    "نومبيدوك_دوكسكراب_جلب_دوك_وبجيكت": "numpydoc.docscrape.get_doc_object",
    "نومبيدوك_دوكسكراب_ديدينت_أسطر": "numpydoc.docscrape.dedent_lines",
    "نومبيدوك_دوكسكراب_ريدير": "numpydoc.docscrape.Reader",
    "نومبيدوك_دوكسكراب_ريدير_ابحث_التالي_نون_يمبتي_سطر": "numpydoc.docscrape.Reader.seek_next_non_empty_line",
    "نومبيدوك_دوكسكراب_ريدير_اطّلع": "numpydoc.docscrape.Reader.peek",
    "نومبيدوك_دوكسكراب_ريدير_اقرأ": "numpydoc.docscrape.Reader.read",
    "نومبيدوك_دوكسكراب_ريدير_اقرأ_إلى_التالي_ونيندينتيد_سطر": "numpydoc.docscrape.Reader.read_to_next_unindented_line",
    "نومبيدوك_دوكسكراب_ريدير_اقرأ_إلى_التالي_يمبتي_سطر": "numpydoc.docscrape.Reader.read_to_next_empty_line",
    "نومبيدوك_دوكسكراب_ريدير_اقرأ_إلى_شرط": "numpydoc.docscrape.Reader.read_to_condition",
    "نومبيدوك_دوكسكراب_ريدير_ريسيت": "numpydoc.docscrape.Reader.reset",
    "نومبيدوك_دوكسكراب_ريدير_هل_يمبتي": "numpydoc.docscrape.Reader.is_empty",
    "نومبيدوك_دوكسكراب_ريدير_يوف": "numpydoc.docscrape.Reader.eof",
    "نومبيدوك_دوكسكراب_ستريب_بلانك_أسطر": "numpydoc.docscrape.strip_blank_lines",
    "نومبيدوك_دوكسكراب_سفينكس_جلب_دوك_وبجيكت": "numpydoc.docscrape_sphinx.get_doc_object",
    "نومبيدوك_دوكسكراب_سفينكس_سفينكس_دوك_نص": "numpydoc.docscrape_sphinx.SphinxDocString",
    "نومبيدوك_دوكسكراب_سفينكس_سفينكس_دوك_نص_حمّل_إعداد": "numpydoc.docscrape_sphinx.SphinxDocString.load_config",
    "نومبيدوك_دوكسكراب_سفينكس_سفينكس_فونكتيون_دوك": "numpydoc.docscrape_sphinx.SphinxFunctionDoc",
    "نومبيدوك_دوكسكراب_سفينكس_سفينكس_كلاس_دوك": "numpydoc.docscrape_sphinx.SphinxClassDoc",
    "نومبيدوك_دوكسكراب_سفينكس_سفينكس_وبج_دوك": "numpydoc.docscrape_sphinx.SphinxObjDoc",
    "نومبيدوك_دوكسكراب_فونكتيون_دوك": "numpydoc.docscrape.FunctionDoc",
    "نومبيدوك_دوكسكراب_فونكتيون_دوك_جلب_فونك": "numpydoc.docscrape.FunctionDoc.get_func",
    "نومبيدوك_دوكسكراب_كلاس_دوك": "numpydoc.docscrape.ClassDoc",
    "نومبيدوك_دوكسكراب_نومبي_دوك_نص": "numpydoc.docscrape.NumpyDocString",
    "نومبيدوك_دوكسكراب_وبج_دوك": "numpydoc.docscrape.ObjDoc",
    "نومبيدوك_سيتوب": "numpydoc.setup",
    "نومبيدوك_فاليدات_جلب_فاليداتيون_تشيكس": "numpydoc.validate.get_validation_checks",
    "نومبيدوك_فاليدات_خطأ": "numpydoc.validate.error",
    "نومبيدوك_فاليدات_فاليدات": "numpydoc.validate.validate",
    "نومبيدوك_فاليدات_فاليداتور": "numpydoc.validate.Validator",
    "نومبيدوك_فاليدات_فاليداتور_باراميتير_نوع": "numpydoc.validate.Validator.parameter_type",
    "نومبيدوك_كسريف_ماك_كسريف": "numpydoc.xref.make_xref",
    "نومبيدوك_كلي_جلب_بارسير": "numpydoc.cli.get_parser",
    "نومبيدوك_كلي_ريندير_وبجيكت": "numpydoc.cli.render_object",
    "نومبيدوك_كلي_فاليدات_وبجيكت": "numpydoc.cli.validate_object",
    "نومبيدوك_كلي_مين": "numpydoc.cli.main",
    "نومبيدوك_نومبيدوك_حدّث_إعداد": "numpydoc.numpydoc.update_config",
    "نومبيدوك_نومبيدوك_ريلابيل_ريفيرينسيس": "numpydoc.numpydoc.relabel_references",
    "نومبيدوك_نومبيدوك_رينام_ريفيرينسيس": "numpydoc.numpydoc.rename_references",
    "نومبيدوك_نومبيدوك_سيتوب": "numpydoc.numpydoc.setup",
    "نومبيدوك_نومبيدوك_طابق_عناصر": "numpydoc.numpydoc.match_items",
    "نومبيدوك_نومبيدوك_كلين_باكريفس": "numpydoc.numpydoc.clean_backrefs",
    "نومبيدوك_نومبيدوك_مانجل_دوكسترينجس": "numpydoc.numpydoc.mangle_docstrings",
    "نومبيدوك_نومبيدوك_مانجل_سيجناتور": "numpydoc.numpydoc.mangle_signature",
    "نومبيدوك_نومبيدوك_مانجلينج_دومين_أساس": "numpydoc.numpydoc.ManglingDomainBase",
    "نومبيدوك_نومبيدوك_مانجلينج_دومين_أساس_وراب_مانجلينج_ديريكتيفيس": "numpydoc.numpydoc.ManglingDomainBase.wrap_mangling_directives",
    "نومبيدوك_نومبيدوك_نومبي_C_دومين": "numpydoc.numpydoc.NumpyCDomain",
    "نومبيدوك_نومبيدوك_نومبي_بيثون_دومين": "numpydoc.numpydoc.NumpyPythonDomain",
    "نومبيدوك_نومبيدوك_وراب_مانجلينج_ديريكتيف": "numpydoc.numpydoc.wrap_mangling_directive",
    "نومبيدوك_هوكس_فاليدات_دوكسترينجس_است_فاليداتور": "numpydoc.hooks.validate_docstrings.AstValidator",
    "نومبيدوك_هوكس_فاليدات_دوكسترينجس_بارس_إعداد": "numpydoc.hooks.validate_docstrings.parse_config",
    "نومبيدوك_هوكس_فاليدات_دوكسترينجس_بروسيس_ملف": "numpydoc.hooks.validate_docstrings.process_file",
    "نومبيدوك_هوكس_فاليدات_دوكسترينجس_دوكسترينج_فيسيتور": "numpydoc.hooks.validate_docstrings.DocstringVisitor",
    "نومبيدوك_هوكس_فاليدات_دوكسترينجس_دوكسترينج_فيسيتور_فيسيت": "numpydoc.hooks.validate_docstrings.DocstringVisitor.visit",
    "نومبيدوك_هوكس_فاليدات_دوكسترينجس_شغّل_هوك": "numpydoc.hooks.validate_docstrings.run_hook",
    "نومبيدوك_هوكس_وتيلس_جد_بروجيكت_روت": "numpydoc.hooks.utils.find_project_root",
}

NUMPYDOC_CONSTS = {
    "نومبيدوك_دوكسكراب_سفينكس_يمبورت_ماتبلوتليب_RE": "numpydoc.docscrape_sphinx.IMPORT_MATPLOTLIB_RE",
    "نومبيدوك_نومبيدوك_HASH_LEN": "numpydoc.numpydoc.HASH_LEN",
    "نومبيدوك_نومبيدوك_ديدوبليكاتيون_TAG": "numpydoc.numpydoc.DEDUPLICATION_TAG",
}

IMPORT_MODULES = ['numpydoc', 'numpydoc.cli', 'numpydoc.docscrape', 'numpydoc.docscrape_sphinx', 'numpydoc.hooks.utils', 'numpydoc.hooks.validate_docstrings', 'numpydoc.numpydoc', 'numpydoc.validate', 'numpydoc.xref']
IMPORT_CHECK = r"(?<![\w.])(?:numpydoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMPYDOC_HELP = [
    "# numpydoc - مكتبة numpydoc للغة APL",
]

_NUMPYDOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numpydoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMPYDOC_CONSTS:
        return NUMPYDOC_CONSTS[word]
    if word in NUMPYDOC_FUNCS:
        return NUMPYDOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMPYDOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMPYDOC_TOKEN.sub(_numpydoc_replace, text)
