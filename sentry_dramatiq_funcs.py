"""مولّد تلقائياً — مكتبة sentry_dramatiq لـ APL.

مكتبة sentry_dramatiq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sentry_dramatiq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SENTRY_DRAMATIQ_FUNCS = {
    "سينتري_دراماتيق_دراماتيق_ميساج_يكستراكتور": "sentry_dramatiq.DramatiqMessageExtractor",
    "سينتري_دراماتيق_دراماتيق_ميساج_يكستراكتور_كونتينت_طول": "sentry_dramatiq.DramatiqMessageExtractor.content_length",
    "سينتري_دراماتيق_دراماتيق_ميساج_يكستراكتور_يكستراكت_ينتو_يفينت": "sentry_dramatiq.DramatiqMessageExtractor.extract_into_event",
    "سينتري_دراماتيق_دراماتيق_ينتيجراتيون": "sentry_dramatiq.DramatiqIntegration",
    "سينتري_دراماتيق_دراماتيق_ينتيجراتيون_سيتوب_ونك": "sentry_dramatiq.DramatiqIntegration.setup_once",
    "سينتري_دراماتيق_سينتري_ميدليوار": "sentry_dramatiq.SentryMiddleware",
    "سينتري_دراماتيق_سينتري_ميدليوار_بعد_بروسيس_ميساج": "sentry_dramatiq.SentryMiddleware.after_process_message",
    "سينتري_دراماتيق_سينتري_ميدليوار_قبل_بروسيس_ميساج": "sentry_dramatiq.SentryMiddleware.before_process_message",
}

SENTRY_DRAMATIQ_CONSTS = {
}

IMPORT_MODULES = ['sentry_dramatiq']
IMPORT_CHECK = r"(?<![\w.])(?:sentry_dramatiq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SENTRY_DRAMATIQ_HELP = [
    "# sentry_dramatiq - مكتبة sentry_dramatiq للغة APL",
]

_SENTRY_DRAMATIQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sentry_dramatiq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SENTRY_DRAMATIQ_CONSTS:
        return SENTRY_DRAMATIQ_CONSTS[word]
    if word in SENTRY_DRAMATIQ_FUNCS:
        return SENTRY_DRAMATIQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SENTRY_DRAMATIQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SENTRY_DRAMATIQ_TOKEN.sub(_sentry_dramatiq_replace, text)
