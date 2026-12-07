"""مولّد تلقائياً — مكتبة pytest_retry لـ APL.

مكتبة pytest_retry للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_retry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RETRY_FUNCS = {
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير": "pytest_retry.retry_plugin.RetryManager",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_بويلد_إعادة_محاولة_ريبورت": "pytest_retry.retry_plugin.RetryManager.build_retry_report",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_ريكورد_نود_إحصاءات": "pytest_retry.retry_plugin.RetryManager.record_node_stats",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_سجل_محاولة": "pytest_retry.retry_plugin.RetryManager.log_attempt",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_سيمبل_اوتكوم": "pytest_retry.retry_plugin.RetryManager.simple_outcome",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_سيمبل_دوراتيون": "pytest_retry.retry_plugin.RetryManager.simple_duration",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_مجموع_محاولات": "pytest_retry.retry_plugin.RetryManager.sum_attempts",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_استثناء_صفّي": "pytest_retry.retry_plugin.ExceptionFilter",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_ادهوكس": "pytest_retry.retry_plugin.pytest_addhooks",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_ادوبتيون": "pytest_retry.retry_plugin.pytest_addoption",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_retry.retry_plugin.pytest_terminal_summary",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_رونتيست_بروتوكول": "pytest_retry.retry_plugin.pytest_runtest_protocol",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_retry.retry_plugin.pytest_runtest_makereport",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_ريبورت_تيستستاتوس": "pytest_retry.retry_plugin.pytest_report_teststatus",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_retry.retry_plugin.pytest_collection_modifyitems",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_كونفيجور": "pytest_retry.retry_plugin.pytest_configure",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_شاولد_هاندل_إعادة_محاولة": "pytest_retry.retry_plugin.should_handle_retry",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_كسديست_هوك": "pytest_retry.retry_plugin.XdistHook",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_كسديست_هوك_بيتيست_كونفيجور_نود": "pytest_retry.retry_plugin.XdistHook.pytest_configure_node",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_كونفيجوراتيون_خطأ": "pytest_retry.retry_plugin.ConfigurationError",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_يملك_ينتيراكتيف_استثناء": "pytest_retry.retry_plugin.has_interactive_exception",
    "بيتيست_إعادة_محاولة_سيرفير_ريبورت_سيرفير": "pytest_retry.server.ReportServer",
    "بيتيست_إعادة_محاولة_سيرفير_ريبورت_سيرفير_شغّل_سيرفير": "pytest_retry.server.ReportServer.run_server",
    "بيتيست_إعادة_محاولة_سيرفير_ريبورت_سيرفير_ينيتياليز_سيرفير": "pytest_retry.server.ReportServer.initialize_server",
    "بيتيست_إعادة_محاولة_سيرفير_ريبورت_هاندلير": "pytest_retry.server.ReportHandler",
    "بيتيست_إعادة_محاولة_سيرفير_ريبورت_هاندلير_ريكورد_محاولة": "pytest_retry.server.ReportHandler.record_attempt",
    "بيتيست_إعادة_محاولة_سيرفير_كلينت_ريبورتير": "pytest_retry.server.ClientReporter",
    "بيتيست_إعادة_محاولة_سيرفير_كلينت_ريبورتير_ريكورد_محاولة": "pytest_retry.server.ClientReporter.record_attempt",
    "بيتيست_إعادة_محاولة_سيرفير_وفلين_ريبورتير": "pytest_retry.server.OfflineReporter",
    "بيتيست_إعادة_محاولة_سيرفير_وفلين_ريبورتير_ريكورد_محاولة": "pytest_retry.server.OfflineReporter.record_attempt",
    "بيتيست_إعادة_محاولة_كونفيجس_ونكنون_افتراضي_خطأ": "pytest_retry.configs.UnknownDefaultError",
    "بيتيست_إعادة_محاولة_هوكس_بيتيست_ضبط_فيلتيريد_يكسيبتيونس": "pytest_retry.hooks.pytest_set_filtered_exceptions",
    "بيتيست_إعادة_محاولة_هوكس_بيتيست_ضبط_يكسكلوديد_يكسيبتيونس": "pytest_retry.hooks.pytest_set_excluded_exceptions",
}

PYTEST_RETRY_CONSTS = {
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_DELAY_HELP_TEXT": "pytest_retry.retry_plugin.DELAY_HELP_TEXT",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_EXIT": "pytest_retry.retry_plugin.EXIT",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_FAIL": "pytest_retry.retry_plugin.FAIL",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_PASS": "pytest_retry.retry_plugin.PASS",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_RETRY": "pytest_retry.retry_plugin.RETRY",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_RETRY_HELP_TEXT": "pytest_retry.retry_plugin.RETRY_HELP_TEXT",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_تيمينج_HELP_TEXT": "pytest_retry.retry_plugin.TIMING_HELP_TEXT",
    "بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_ريتريس_HELP_TEXT": "pytest_retry.retry_plugin.RETRIES_HELP_TEXT",
    "بيتيست_إعادة_محاولة_كونفيجس_RETRY_DELAY": "pytest_retry.configs.RETRY_DELAY",
    "بيتيست_إعادة_محاولة_كونفيجس_RETRY_اوتكوم": "pytest_retry.configs.RETRY_OUTCOME",
    "بيتيست_إعادة_محاولة_كونفيجس_ريتريس": "pytest_retry.configs.RETRIES",
    "بيتيست_إعادة_محاولة_كونفيجس_كومولاتيف_تيمينج": "pytest_retry.configs.CUMULATIVE_TIMING",
}

IMPORT_MODULES = ['pytest_retry', 'pytest_retry.configs', 'pytest_retry.hooks', 'pytest_retry.retry_plugin', 'pytest_retry.server']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_retry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RETRY_HELP = [
    "# pytest_retry - مكتبة pytest_retry للغة APL",
]

_PYTEST_RETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_retry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RETRY_CONSTS:
        return PYTEST_RETRY_CONSTS[word]
    if word in PYTEST_RETRY_FUNCS:
        return PYTEST_RETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RETRY_TOKEN.sub(_pytest_retry_replace, text)
