Last updated: 2026-12-08

# مكتبة flake8_noqa للغة APL

مكتبة flake8_noqa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flake8_noqa`.

## التثبيت

```
عمار مكتبة تحميل flake8_noqa
```

أو من داخل مشروعك:

```apl
استورد flake8_noqa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flake8_noqa`، فلازم تكون متسطبة:

```
pip install flake8-noqa
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 28، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاك_8_نوقا_نوقا_تشيكير_خيارات` | `flake8_noqa.noqa_checker.Options` | دالة |
| `فلاك_8_نوقا_نوقا_تشيكير_ميساج` | `flake8_noqa.noqa_checker.Message` | دالة |
| `فلاك_8_نوقا_نوقا_تشيكير_ميساج_نص` | `flake8_noqa.noqa_checker.Message.text` | دالة |
| `فلاك_8_نوقا_نوقا_تشيكير_نوقا_تشيكير` | `flake8_noqa.noqa_checker.NoqaChecker` | دالة |
| `فلاك_8_نوقا_نوقا_تشيكير_نوقا_تشيكير_بارس_خيارات` | `flake8_noqa.noqa_checker.NoqaChecker.parse_options` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_خيارات` | `flake8_noqa.noqa_filter.Options` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ريبورت` | `flake8_noqa.noqa_filter.Report` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ريبورت_أضف_ريبورت` | `flake8_noqa.noqa_filter.Report.add_report` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ريبورت_ريبورتس_فروم` | `flake8_noqa.noqa_filter.Report.reports_from` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_فيولاتيون` | `flake8_noqa.noqa_filter.Violation` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_فيولاتيون_هل_ينلين_يجنوريد` | `flake8_noqa.noqa_filter.Violation.is_inline_ignored` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ملف_تشيكير` | `flake8_noqa.noqa_filter.FileChecker` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ملف_تشيكير_ريبورت` | `flake8_noqa.noqa_filter.FileChecker.report` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ملف_تشيكير_شغّل_تشيكس` | `flake8_noqa.noqa_filter.FileChecker.run_checks` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ميساج` | `flake8_noqa.noqa_filter.Message` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_ميساج_نص` | `flake8_noqa.noqa_filter.Message.text` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي` | `flake8_noqa.noqa_filter.NoqaFilter` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_أضف_خيارات` | `flake8_noqa.noqa_filter.NoqaFilter.add_options` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_امسح_فيلتيرس` | `flake8_noqa.noqa_filter.NoqaFilter.clear_filters` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_بارس_خيارات` | `flake8_noqa.noqa_filter.NoqaFilter.parse_options` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_فيلتيرس` | `flake8_noqa.noqa_filter.NoqaFilter.filters` | دالة |
| `فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_فيولاتيونس` | `flake8_noqa.noqa_filter.NoqaFilter.violations` | دالة |
| `فلاك_8_نوقا_نوقا_كومينت_ملف_كومينت` | `flake8_noqa.noqa_comment.FileComment` | دالة |
| `فلاك_8_نوقا_نوقا_كومينت_ملف_كومينت_طابق` | `flake8_noqa.noqa_comment.FileComment.match` | دالة |
| `فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت` | `flake8_noqa.noqa_comment.InlineComment` | دالة |
| `فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت_أضف_كومينت` | `flake8_noqa.noqa_comment.InlineComment.add_comment` | دالة |
| `فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت_طابق` | `flake8_noqa.noqa_comment.InlineComment.match` | دالة |
| `فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت_ملف_كومينتس` | `flake8_noqa.noqa_comment.InlineComment.file_comments` | دالة |
| `فلاك_8_نوقا_نوقا_تشيكير_TYPE_تشيكينج` | `flake8_noqa.noqa_checker.TYPE_CHECKING` | ثابت |
| `فلاك_8_نوقا_نوقا_صفّي_TYPE_تشيكينج` | `flake8_noqa.noqa_filter.TYPE_CHECKING` | ثابت |
| `فلاك_8_نوقا_نوقا_كومينت_TYPE_تشيكينج` | `flake8_noqa.noqa_comment.TYPE_CHECKING` | ثابت |
