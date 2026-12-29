Last updated: 2026-12-07

# مكتبة pytest_retry للغة APL

مكتبة pytest_retry للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_retry`.

## التثبيت

```
عمار مكتبة تحميل pytest_retry
```

أو من داخل مشروعك:

```apl
استورد pytest_retry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_retry`، فلازم تكون متسطبة:

```
pip install pytest-retry
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 33، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير` | `pytest_retry.retry_plugin.RetryManager` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_بويلد_إعادة_محاولة_ريبورت` | `pytest_retry.retry_plugin.RetryManager.build_retry_report` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_ريكورد_نود_إحصاءات` | `pytest_retry.retry_plugin.RetryManager.record_node_stats` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_سجل_محاولة` | `pytest_retry.retry_plugin.RetryManager.log_attempt` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_سيمبل_اوتكوم` | `pytest_retry.retry_plugin.RetryManager.simple_outcome` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_سيمبل_دوراتيون` | `pytest_retry.retry_plugin.RetryManager.simple_duration` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_إعادة_محاولة_ماناجير_مجموع_محاولات` | `pytest_retry.retry_plugin.RetryManager.sum_attempts` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_استثناء_صفّي` | `pytest_retry.retry_plugin.ExceptionFilter` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_ادهوكس` | `pytest_retry.retry_plugin.pytest_addhooks` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_ادوبتيون` | `pytest_retry.retry_plugin.pytest_addoption` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_retry.retry_plugin.pytest_terminal_summary` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_رونتيست_بروتوكول` | `pytest_retry.retry_plugin.pytest_runtest_protocol` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `pytest_retry.retry_plugin.pytest_runtest_makereport` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_ريبورت_تيستستاتوس` | `pytest_retry.retry_plugin.pytest_report_teststatus` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_كوليكتيون_موديفيتيمس` | `pytest_retry.retry_plugin.pytest_collection_modifyitems` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_بيتيست_كونفيجور` | `pytest_retry.retry_plugin.pytest_configure` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_شاولد_هاندل_إعادة_محاولة` | `pytest_retry.retry_plugin.should_handle_retry` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_كسديست_هوك` | `pytest_retry.retry_plugin.XdistHook` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_كسديست_هوك_بيتيست_كونفيجور_نود` | `pytest_retry.retry_plugin.XdistHook.pytest_configure_node` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_كونفيجوراتيون_خطأ` | `pytest_retry.retry_plugin.ConfigurationError` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_يملك_ينتيراكتيف_استثناء` | `pytest_retry.retry_plugin.has_interactive_exception` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_ريبورت_سيرفير` | `pytest_retry.server.ReportServer` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_ريبورت_سيرفير_شغّل_سيرفير` | `pytest_retry.server.ReportServer.run_server` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_ريبورت_سيرفير_ينيتياليز_سيرفير` | `pytest_retry.server.ReportServer.initialize_server` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_ريبورت_هاندلير` | `pytest_retry.server.ReportHandler` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_ريبورت_هاندلير_ريكورد_محاولة` | `pytest_retry.server.ReportHandler.record_attempt` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_كلينت_ريبورتير` | `pytest_retry.server.ClientReporter` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_كلينت_ريبورتير_ريكورد_محاولة` | `pytest_retry.server.ClientReporter.record_attempt` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_وفلين_ريبورتير` | `pytest_retry.server.OfflineReporter` | دالة |
| `بيتيست_إعادة_محاولة_سيرفير_وفلين_ريبورتير_ريكورد_محاولة` | `pytest_retry.server.OfflineReporter.record_attempt` | دالة |
| `بيتيست_إعادة_محاولة_كونفيجس_ونكنون_افتراضي_خطأ` | `pytest_retry.configs.UnknownDefaultError` | دالة |
| `بيتيست_إعادة_محاولة_هوكس_بيتيست_ضبط_فيلتيريد_يكسيبتيونس` | `pytest_retry.hooks.pytest_set_filtered_exceptions` | دالة |
| `بيتيست_إعادة_محاولة_هوكس_بيتيست_ضبط_يكسكلوديد_يكسيبتيونس` | `pytest_retry.hooks.pytest_set_excluded_exceptions` | دالة |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_DELAY_HELP_TEXT` | `pytest_retry.retry_plugin.DELAY_HELP_TEXT` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_EXIT` | `pytest_retry.retry_plugin.EXIT` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_FAIL` | `pytest_retry.retry_plugin.FAIL` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_PASS` | `pytest_retry.retry_plugin.PASS` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_RETRY` | `pytest_retry.retry_plugin.RETRY` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_RETRY_HELP_TEXT` | `pytest_retry.retry_plugin.RETRY_HELP_TEXT` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_تيمينج_HELP_TEXT` | `pytest_retry.retry_plugin.TIMING_HELP_TEXT` | ثابت |
| `بيتيست_إعادة_محاولة_إعادة_محاولة_بلوجين_ريتريس_HELP_TEXT` | `pytest_retry.retry_plugin.RETRIES_HELP_TEXT` | ثابت |
| `بيتيست_إعادة_محاولة_كونفيجس_RETRY_DELAY` | `pytest_retry.configs.RETRY_DELAY` | ثابت |
| `بيتيست_إعادة_محاولة_كونفيجس_RETRY_اوتكوم` | `pytest_retry.configs.RETRY_OUTCOME` | ثابت |
| `بيتيست_إعادة_محاولة_كونفيجس_ريتريس` | `pytest_retry.configs.RETRIES` | ثابت |
| `بيتيست_إعادة_محاولة_كونفيجس_كومولاتيف_تيمينج` | `pytest_retry.configs.CUMULATIVE_TIMING` | ثابت |
