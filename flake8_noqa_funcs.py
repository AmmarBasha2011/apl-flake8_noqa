"""مولّد تلقائياً — مكتبة flake8_noqa لـ APL.

مكتبة flake8_noqa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_noqa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_NOQA_FUNCS = {
    "فلاك_8_نوقا_نوقا_تشيكير_خيارات": "flake8_noqa.noqa_checker.Options",
    "فلاك_8_نوقا_نوقا_تشيكير_ميساج": "flake8_noqa.noqa_checker.Message",
    "فلاك_8_نوقا_نوقا_تشيكير_ميساج_نص": "flake8_noqa.noqa_checker.Message.text",
    "فلاك_8_نوقا_نوقا_تشيكير_نوقا_تشيكير": "flake8_noqa.noqa_checker.NoqaChecker",
    "فلاك_8_نوقا_نوقا_تشيكير_نوقا_تشيكير_بارس_خيارات": "flake8_noqa.noqa_checker.NoqaChecker.parse_options",
    "فلاك_8_نوقا_نوقا_صفّي_خيارات": "flake8_noqa.noqa_filter.Options",
    "فلاك_8_نوقا_نوقا_صفّي_ريبورت": "flake8_noqa.noqa_filter.Report",
    "فلاك_8_نوقا_نوقا_صفّي_ريبورت_أضف_ريبورت": "flake8_noqa.noqa_filter.Report.add_report",
    "فلاك_8_نوقا_نوقا_صفّي_ريبورت_ريبورتس_فروم": "flake8_noqa.noqa_filter.Report.reports_from",
    "فلاك_8_نوقا_نوقا_صفّي_فيولاتيون": "flake8_noqa.noqa_filter.Violation",
    "فلاك_8_نوقا_نوقا_صفّي_فيولاتيون_هل_ينلين_يجنوريد": "flake8_noqa.noqa_filter.Violation.is_inline_ignored",
    "فلاك_8_نوقا_نوقا_صفّي_ملف_تشيكير": "flake8_noqa.noqa_filter.FileChecker",
    "فلاك_8_نوقا_نوقا_صفّي_ملف_تشيكير_ريبورت": "flake8_noqa.noqa_filter.FileChecker.report",
    "فلاك_8_نوقا_نوقا_صفّي_ملف_تشيكير_شغّل_تشيكس": "flake8_noqa.noqa_filter.FileChecker.run_checks",
    "فلاك_8_نوقا_نوقا_صفّي_ميساج": "flake8_noqa.noqa_filter.Message",
    "فلاك_8_نوقا_نوقا_صفّي_ميساج_نص": "flake8_noqa.noqa_filter.Message.text",
    "فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي": "flake8_noqa.noqa_filter.NoqaFilter",
    "فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_أضف_خيارات": "flake8_noqa.noqa_filter.NoqaFilter.add_options",
    "فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_امسح_فيلتيرس": "flake8_noqa.noqa_filter.NoqaFilter.clear_filters",
    "فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_بارس_خيارات": "flake8_noqa.noqa_filter.NoqaFilter.parse_options",
    "فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_فيلتيرس": "flake8_noqa.noqa_filter.NoqaFilter.filters",
    "فلاك_8_نوقا_نوقا_صفّي_نوقا_صفّي_فيولاتيونس": "flake8_noqa.noqa_filter.NoqaFilter.violations",
    "فلاك_8_نوقا_نوقا_كومينت_ملف_كومينت": "flake8_noqa.noqa_comment.FileComment",
    "فلاك_8_نوقا_نوقا_كومينت_ملف_كومينت_طابق": "flake8_noqa.noqa_comment.FileComment.match",
    "فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت": "flake8_noqa.noqa_comment.InlineComment",
    "فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت_أضف_كومينت": "flake8_noqa.noqa_comment.InlineComment.add_comment",
    "فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت_طابق": "flake8_noqa.noqa_comment.InlineComment.match",
    "فلاك_8_نوقا_نوقا_كومينت_ينلين_كومينت_ملف_كومينتس": "flake8_noqa.noqa_comment.InlineComment.file_comments",
}

FLAKE8_NOQA_CONSTS = {
    "فلاك_8_نوقا_نوقا_تشيكير_TYPE_تشيكينج": "flake8_noqa.noqa_checker.TYPE_CHECKING",
    "فلاك_8_نوقا_نوقا_صفّي_TYPE_تشيكينج": "flake8_noqa.noqa_filter.TYPE_CHECKING",
    "فلاك_8_نوقا_نوقا_كومينت_TYPE_تشيكينج": "flake8_noqa.noqa_comment.TYPE_CHECKING",
}

IMPORT_MODULES = ['flake8_noqa', 'flake8_noqa.noqa_checker', 'flake8_noqa.noqa_comment', 'flake8_noqa.noqa_filter']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_noqa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_NOQA_HELP = [
    "# flake8_noqa - مكتبة flake8_noqa للغة APL",
]

_FLAKE8_NOQA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_noqa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_NOQA_CONSTS:
        return FLAKE8_NOQA_CONSTS[word]
    if word in FLAKE8_NOQA_FUNCS:
        return FLAKE8_NOQA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_NOQA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_NOQA_TOKEN.sub(_flake8_noqa_replace, text)
