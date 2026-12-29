Last updated: 2026-12-04

# مكتبة numpydoc للغة APL

مكتبة numpydoc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `numpydoc`.

## التثبيت

```
عمار مكتبة تحميل numpydoc
```

أو من داخل مشروعك:

```apl
استورد numpydoc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `numpydoc`، فلازم تكون متسطبة:

```
pip install numpydoc
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 57، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نومبيدوك_دوكسكراب_باراميتير` | `numpydoc.docscrape.Parameter` | دالة |
| `نومبيدوك_دوكسكراب_بارس_خطأ` | `numpydoc.docscrape.ParseError` | دالة |
| `نومبيدوك_دوكسكراب_جلب_دوك_وبجيكت` | `numpydoc.docscrape.get_doc_object` | دالة |
| `نومبيدوك_دوكسكراب_ديدينت_أسطر` | `numpydoc.docscrape.dedent_lines` | دالة |
| `نومبيدوك_دوكسكراب_ريدير` | `numpydoc.docscrape.Reader` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_ابحث_التالي_نون_يمبتي_سطر` | `numpydoc.docscrape.Reader.seek_next_non_empty_line` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_اطّلع` | `numpydoc.docscrape.Reader.peek` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_اقرأ` | `numpydoc.docscrape.Reader.read` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_اقرأ_إلى_التالي_ونيندينتيد_سطر` | `numpydoc.docscrape.Reader.read_to_next_unindented_line` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_اقرأ_إلى_التالي_يمبتي_سطر` | `numpydoc.docscrape.Reader.read_to_next_empty_line` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_اقرأ_إلى_شرط` | `numpydoc.docscrape.Reader.read_to_condition` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_ريسيت` | `numpydoc.docscrape.Reader.reset` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_هل_يمبتي` | `numpydoc.docscrape.Reader.is_empty` | دالة |
| `نومبيدوك_دوكسكراب_ريدير_يوف` | `numpydoc.docscrape.Reader.eof` | دالة |
| `نومبيدوك_دوكسكراب_ستريب_بلانك_أسطر` | `numpydoc.docscrape.strip_blank_lines` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_جلب_دوك_وبجيكت` | `numpydoc.docscrape_sphinx.get_doc_object` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_سفينكس_دوك_نص` | `numpydoc.docscrape_sphinx.SphinxDocString` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_سفينكس_دوك_نص_حمّل_إعداد` | `numpydoc.docscrape_sphinx.SphinxDocString.load_config` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_سفينكس_فونكتيون_دوك` | `numpydoc.docscrape_sphinx.SphinxFunctionDoc` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_سفينكس_كلاس_دوك` | `numpydoc.docscrape_sphinx.SphinxClassDoc` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_سفينكس_وبج_دوك` | `numpydoc.docscrape_sphinx.SphinxObjDoc` | دالة |
| `نومبيدوك_دوكسكراب_فونكتيون_دوك` | `numpydoc.docscrape.FunctionDoc` | دالة |
| `نومبيدوك_دوكسكراب_فونكتيون_دوك_جلب_فونك` | `numpydoc.docscrape.FunctionDoc.get_func` | دالة |
| `نومبيدوك_دوكسكراب_كلاس_دوك` | `numpydoc.docscrape.ClassDoc` | دالة |
| `نومبيدوك_دوكسكراب_نومبي_دوك_نص` | `numpydoc.docscrape.NumpyDocString` | دالة |
| `نومبيدوك_دوكسكراب_وبج_دوك` | `numpydoc.docscrape.ObjDoc` | دالة |
| `نومبيدوك_سيتوب` | `numpydoc.setup` | دالة |
| `نومبيدوك_فاليدات_جلب_فاليداتيون_تشيكس` | `numpydoc.validate.get_validation_checks` | دالة |
| `نومبيدوك_فاليدات_خطأ` | `numpydoc.validate.error` | دالة |
| `نومبيدوك_فاليدات_فاليدات` | `numpydoc.validate.validate` | دالة |
| `نومبيدوك_فاليدات_فاليداتور` | `numpydoc.validate.Validator` | دالة |
| `نومبيدوك_فاليدات_فاليداتور_باراميتير_نوع` | `numpydoc.validate.Validator.parameter_type` | دالة |
| `نومبيدوك_كسريف_ماك_كسريف` | `numpydoc.xref.make_xref` | دالة |
| `نومبيدوك_كلي_جلب_بارسير` | `numpydoc.cli.get_parser` | دالة |
| `نومبيدوك_كلي_ريندير_وبجيكت` | `numpydoc.cli.render_object` | دالة |
| `نومبيدوك_كلي_فاليدات_وبجيكت` | `numpydoc.cli.validate_object` | دالة |
| `نومبيدوك_كلي_مين` | `numpydoc.cli.main` | دالة |
| `نومبيدوك_نومبيدوك_حدّث_إعداد` | `numpydoc.numpydoc.update_config` | دالة |
| `نومبيدوك_نومبيدوك_ريلابيل_ريفيرينسيس` | `numpydoc.numpydoc.relabel_references` | دالة |
| `نومبيدوك_نومبيدوك_رينام_ريفيرينسيس` | `numpydoc.numpydoc.rename_references` | دالة |
| `نومبيدوك_نومبيدوك_سيتوب` | `numpydoc.numpydoc.setup` | دالة |
| `نومبيدوك_نومبيدوك_طابق_عناصر` | `numpydoc.numpydoc.match_items` | دالة |
| `نومبيدوك_نومبيدوك_كلين_باكريفس` | `numpydoc.numpydoc.clean_backrefs` | دالة |
| `نومبيدوك_نومبيدوك_مانجل_دوكسترينجس` | `numpydoc.numpydoc.mangle_docstrings` | دالة |
| `نومبيدوك_نومبيدوك_مانجل_سيجناتور` | `numpydoc.numpydoc.mangle_signature` | دالة |
| `نومبيدوك_نومبيدوك_مانجلينج_دومين_أساس` | `numpydoc.numpydoc.ManglingDomainBase` | دالة |
| `نومبيدوك_نومبيدوك_مانجلينج_دومين_أساس_وراب_مانجلينج_ديريكتيفيس` | `numpydoc.numpydoc.ManglingDomainBase.wrap_mangling_directives` | دالة |
| `نومبيدوك_نومبيدوك_نومبي_C_دومين` | `numpydoc.numpydoc.NumpyCDomain` | دالة |
| `نومبيدوك_نومبيدوك_نومبي_بيثون_دومين` | `numpydoc.numpydoc.NumpyPythonDomain` | دالة |
| `نومبيدوك_نومبيدوك_وراب_مانجلينج_ديريكتيف` | `numpydoc.numpydoc.wrap_mangling_directive` | دالة |
| `نومبيدوك_هوكس_فاليدات_دوكسترينجس_است_فاليداتور` | `numpydoc.hooks.validate_docstrings.AstValidator` | دالة |
| `نومبيدوك_هوكس_فاليدات_دوكسترينجس_بارس_إعداد` | `numpydoc.hooks.validate_docstrings.parse_config` | دالة |
| `نومبيدوك_هوكس_فاليدات_دوكسترينجس_بروسيس_ملف` | `numpydoc.hooks.validate_docstrings.process_file` | دالة |
| `نومبيدوك_هوكس_فاليدات_دوكسترينجس_دوكسترينج_فيسيتور` | `numpydoc.hooks.validate_docstrings.DocstringVisitor` | دالة |
| `نومبيدوك_هوكس_فاليدات_دوكسترينجس_دوكسترينج_فيسيتور_فيسيت` | `numpydoc.hooks.validate_docstrings.DocstringVisitor.visit` | دالة |
| `نومبيدوك_هوكس_فاليدات_دوكسترينجس_شغّل_هوك` | `numpydoc.hooks.validate_docstrings.run_hook` | دالة |
| `نومبيدوك_هوكس_وتيلس_جد_بروجيكت_روت` | `numpydoc.hooks.utils.find_project_root` | دالة |
| `نومبيدوك_دوكسكراب_سفينكس_يمبورت_ماتبلوتليب_RE` | `numpydoc.docscrape_sphinx.IMPORT_MATPLOTLIB_RE` | ثابت |
| `نومبيدوك_نومبيدوك_HASH_LEN` | `numpydoc.numpydoc.HASH_LEN` | ثابت |
| `نومبيدوك_نومبيدوك_ديدوبليكاتيون_TAG` | `numpydoc.numpydoc.DEDUPLICATION_TAG` | ثابت |
