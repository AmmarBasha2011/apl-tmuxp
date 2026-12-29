Last updated: 2026-12-05

# مكتبة tmuxp للغة APL

مكتبة tmuxp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tmuxp`.

## التثبيت

```
عمار مكتبة تحميل tmuxp
```

أو من داخل مشروعك:

```apl
استورد tmuxp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tmuxp`، فلازم تكون متسطبة:

```
pip install tmuxp
```

## الكلمات اللي بتضيفها

**188 عنصراً عربياً** (الدوال: 157، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تموكسب_بلوجين_إعداد` | `tmuxp.plugin.Config` | دالة |
| `تموكسب_بلوجين_تموكسب_بلوجين` | `tmuxp.plugin.TmuxpPlugin` | دالة |
| `تموكسب_بلوجين_تموكسب_بلوجين_بعد_نافذة_فينيشيد` | `tmuxp.plugin.TmuxpPlugin.after_window_finished` | دالة |
| `تموكسب_بلوجين_تموكسب_بلوجين_ريتاتش` | `tmuxp.plugin.TmuxpPlugin.reattach` | دالة |
| `تموكسب_بلوجين_تموكسب_بلوجين_عند_نافذة_إنشاء` | `tmuxp.plugin.TmuxpPlugin.on_window_create` | دالة |
| `تموكسب_بلوجين_تموكسب_بلوجين_قبل_سكريبت` | `tmuxp.plugin.TmuxpPlugin.before_script` | دالة |
| `تموكسب_بلوجين_تموكسب_بلوجين_قبل_وركسباك_بويلدير` | `tmuxp.plugin.TmuxpPlugin.before_workspace_builder` | دالة |
| `تموكسب_بلوجين_سيتوب_بلوجين_إعداد` | `tmuxp.plugin.setup_plugin_config` | دالة |
| `تموكسب_بلوجين_فاليدات_بلوجين_إعداد` | `tmuxp.plugin.validate_plugin_config` | دالة |
| `تموكسب_سجل_تموكسب_لوجير_ادابتير` | `tmuxp.log.TmuxpLoggerAdapter` | دالة |
| `تموكسب_سجل_تموكسب_لوجير_ادابتير_بروسيس` | `tmuxp.log.TmuxpLoggerAdapter.process` | دالة |
| `تموكسب_سجل_تموكسب_يتشو` | `tmuxp.log.tmuxp_echo` | دالة |
| `تموكسب_سجل_ديبوج_سجل_تيمبلات` | `tmuxp.log.debug_log_template` | دالة |
| `تموكسب_سجل_ديبوج_سجل_فورماتير` | `tmuxp.log.DebugLogFormatter` | دالة |
| `تموكسب_سجل_ديبوج_سجل_فورماتير_تيمبلات` | `tmuxp.log.DebugLogFormatter.template` | دالة |
| `تموكسب_سجل_سجل_فورماتير` | `tmuxp.log.LogFormatter` | دالة |
| `تموكسب_سجل_سجل_فورماتير_تيمبلات` | `tmuxp.log.LogFormatter.template` | دالة |
| `تموكسب_سجل_سجل_فورماتير_فورمات` | `tmuxp.log.LogFormatter.format` | دالة |
| `تموكسب_سجل_سيتوب_سجل_ملف` | `tmuxp.log.setup_log_file` | دالة |
| `تموكسب_سجل_سيتوب_لوجير` | `tmuxp.log.setup_logger` | دالة |
| `تموكسب_سجل_ضبط_ستيل` | `tmuxp.log.set_style` | دالة |
| `تموكسب_شيل_جلب_بتبيثون` | `tmuxp.shell.get_ptpython` | دالة |
| `تموكسب_شيل_جلب_بتيبيثون` | `tmuxp.shell.get_ptipython` | دالة |
| `تموكسب_شيل_جلب_بيثون` | `tmuxp.shell.get_bpython` | دالة |
| `تموكسب_شيل_جلب_كود` | `tmuxp.shell.get_code` | دالة |
| `تموكسب_شيل_جلب_لاونتش_ارجس` | `tmuxp.shell.get_launch_args` | دالة |
| `تموكسب_شيل_جلب_يبيثون` | `tmuxp.shell.get_ipython` | دالة |
| `تموكسب_شيل_جلب_يبيثون_ارجومينتس` | `tmuxp.shell.get_ipython_arguments` | دالة |
| `تموكسب_شيل_ديتيكت_بيست_شيل` | `tmuxp.shell.detect_best_shell` | دالة |
| `تموكسب_شيل_لاونتش` | `tmuxp.shell.launch` | دالة |
| `تموكسب_شيل_يملك_بتبيثون` | `tmuxp.shell.has_ptpython` | دالة |
| `تموكسب_شيل_يملك_بتيبيثون` | `tmuxp.shell.has_ptipython` | دالة |
| `تموكسب_شيل_يملك_بيثون` | `tmuxp.shell.has_bpython` | دالة |
| `تموكسب_شيل_يملك_يبيثون` | `tmuxp.shell.has_ipython` | دالة |
| `تموكسب_كلي_CLI_ناميسباك` | `tmuxp.cli.CLINamespace` | دالة |
| `تموكسب_كلي_إنشاء_بارسير` | `tmuxp.cli.create_parser` | دالة |
| `تموكسب_كلي_حمّل_CLI_حمّل_ناميسباك` | `tmuxp.cli.load.CLILoadNamespace` | دالة |
| `تموكسب_كلي_حمّل_إنشاء_حمّل_سوبارسير` | `tmuxp.cli.load.create_load_subparser` | دالة |
| `تموكسب_كلي_حمّل_حمّل_بلوجينس` | `tmuxp.cli.load.load_plugins` | دالة |
| `تموكسب_كلي_حمّل_حمّل_وركسباك` | `tmuxp.cli.load.load_workspace` | دالة |
| `تموكسب_كلي_حمّل_كوماند_حمّل` | `tmuxp.cli.load.command_load` | دالة |
| `تموكسب_كلي_ديبوج_معلومات_CLI_ديبوج_معلومات_ناميسباك` | `tmuxp.cli.debug_info.CLIDebugInfoNamespace` | دالة |
| `تموكسب_كلي_ديبوج_معلومات_إنشاء_ديبوج_معلومات_سوبارسير` | `tmuxp.cli.debug_info.create_debug_info_subparser` | دالة |
| `تموكسب_كلي_ديبوج_معلومات_كوماند_ديبوج_معلومات` | `tmuxp.cli.debug_info.command_debug_info` | دالة |
| `تموكسب_كلي_ستارتوب` | `tmuxp.cli.startup` | دالة |
| `تموكسب_كلي_سيرتش_CLI_سيرتش_ناميسباك` | `tmuxp.cli.search.CLISearchNamespace` | دالة |
| `تموكسب_كلي_سيرتش_إنشاء_سيرتش_سوبارسير` | `tmuxp.cli.search.create_search_subparser` | دالة |
| `تموكسب_كلي_سيرتش_بارس_كويري_تيرمس` | `tmuxp.cli.search.parse_query_terms` | دالة |
| `تموكسب_كلي_سيرتش_جد_سيرتش_مطابقات` | `tmuxp.cli.search.find_search_matches` | دالة |
| `تموكسب_كلي_سيرتش_سيرتش_باتيرن` | `tmuxp.cli.search.SearchPattern` | دالة |
| `تموكسب_كلي_سيرتش_سيرتش_توكين` | `tmuxp.cli.search.SearchToken` | دالة |
| `تموكسب_كلي_سيرتش_كوماند_سيرتش` | `tmuxp.cli.search.command_search` | دالة |
| `تموكسب_كلي_سيرتش_كومبيل_سيرتش_باتيرنس` | `tmuxp.cli.search.compile_search_patterns` | دالة |
| `تموكسب_كلي_سيرتش_نورماليز_فيلدس` | `tmuxp.cli.search.normalize_fields` | دالة |
| `تموكسب_كلي_سيرتش_هيغليغت_مطابقات` | `tmuxp.cli.search.highlight_matches` | دالة |
| `تموكسب_كلي_سيرتش_وركسباك_سيرتش_نتيجة` | `tmuxp.cli.search.WorkspaceSearchResult` | دالة |
| `تموكسب_كلي_سيرتش_وركسباك_فيلدس` | `tmuxp.cli.search.WorkspaceFields` | دالة |
| `تموكسب_كلي_سيرتش_يفالوات_طابق` | `tmuxp.cli.search.evaluate_match` | دالة |
| `تموكسب_كلي_سيرتش_يكستراكت_وركسباك_فيلدس` | `tmuxp.cli.search.extract_workspace_fields` | دالة |
| `تموكسب_كلي_سيرتش_ينفاليد_فيلد_خطأ` | `tmuxp.cli.search.InvalidFieldError` | دالة |
| `تموكسب_كلي_شيل_CLI_شيل_ناميسباك` | `tmuxp.cli.shell.CLIShellNamespace` | دالة |
| `تموكسب_كلي_شيل_إنشاء_شيل_سوبارسير` | `tmuxp.cli.shell.create_shell_subparser` | دالة |
| `تموكسب_كلي_شيل_كوماند_شيل` | `tmuxp.cli.shell.command_shell` | دالة |
| `تموكسب_كلي_فريز_CLI_فريز_ناميسباك` | `tmuxp.cli.freeze.CLIFreezeNamespace` | دالة |
| `تموكسب_كلي_فريز_إنشاء_فريز_سوبارسير` | `tmuxp.cli.freeze.create_freeze_subparser` | دالة |
| `تموكسب_كلي_فريز_كوماند_فريز` | `tmuxp.cli.freeze.command_freeze` | دالة |
| `تموكسب_كلي_كلي` | `tmuxp.cli.cli` | دالة |
| `تموكسب_كلي_كونفيرت_إنشاء_كونفيرت_سوبارسير` | `tmuxp.cli.convert.create_convert_subparser` | دالة |
| `تموكسب_كلي_كونفيرت_كوماند_كونفيرت` | `tmuxp.cli.convert.command_convert` | دالة |
| `تموكسب_كلي_كونفيرت_كونفيرت_ونكنون_ملف_نوع` | `tmuxp.cli.convert.ConvertUnknownFileType` | دالة |
| `تموكسب_كلي_لس_CLI_لس_ناميسباك` | `tmuxp.cli.ls.CLILsNamespace` | دالة |
| `تموكسب_كلي_لس_إنشاء_لس_سوبارسير` | `tmuxp.cli.ls.create_ls_subparser` | دالة |
| `تموكسب_كلي_لس_كوماند_لس` | `tmuxp.cli.ls.command_ls` | دالة |
| `تموكسب_كلي_لس_وركسباك_معلومات` | `tmuxp.cli.ls.WorkspaceInfo` | دالة |
| `تموكسب_كلي_وتيلس_برومبت` | `tmuxp.cli.utils.prompt` | دالة |
| `تموكسب_كلي_وتيلس_برومبت_تشويسيس` | `tmuxp.cli.utils.prompt_choices` | دالة |
| `تموكسب_كلي_وتيلس_برومبت_منطقي` | `tmuxp.cli.utils.prompt_bool` | دالة |
| `تموكسب_كلي_وتيلس_برومبت_يس_نو` | `tmuxp.cli.utils.prompt_yes_no` | دالة |
| `تموكسب_كلي_يديت_إنشاء_يديت_سوبارسير` | `tmuxp.cli.edit.create_edit_subparser` | دالة |
| `تموكسب_كلي_يديت_كوماند_يديت` | `tmuxp.cli.edit.command_edit` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_إنشاء_يمبورت_سوبارسير` | `tmuxp.cli.import_config.create_import_subparser` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_جلب_تموكسيناتور_دير` | `tmuxp.cli.import_config.get_tmuxinator_dir` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_جلب_تيموسيل_دير` | `tmuxp.cli.import_config.get_teamocil_dir` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_كوماند_يمبورت` | `tmuxp.cli.import_config.command_import` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_كوماند_يمبورت_تموكسيناتور` | `tmuxp.cli.import_config.command_import_tmuxinator` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_كوماند_يمبورت_تيموسيل` | `tmuxp.cli.import_config.command_import_teamocil` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_يمبورت_إعداد` | `tmuxp.cli.import_config.import_config` | دالة |
| `تموكسب_كلي_يمبورت_إعداد_يمبورت_إعداد_فن` | `tmuxp.cli.import_config.ImportConfigFn` | دالة |
| `تموكسب_وتيل_جلب_بان` | `tmuxp.util.get_pane` | دالة |
| `تموكسب_وتيل_جلب_سيسيون` | `tmuxp.util.get_session` | دالة |
| `تموكسب_وتيل_جلب_كورينت_بان` | `tmuxp.util.get_current_pane` | دالة |
| `تموكسب_وتيل_جلب_نافذة` | `tmuxp.util.get_window` | دالة |
| `تموكسب_وتيل_شغّل_قبل_سكريبت` | `tmuxp.util.run_before_script` | دالة |
| `تموكسب_وتيل_وه_مي_زش_اوتو_تيتل` | `tmuxp.util.oh_my_zsh_auto_title` | دالة |
| `تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول` | `tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol` | دالة |
| `تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول_بويلد` | `tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol.build` | دالة |
| `تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول_جد_كورينت_اتاتشيد_سيسيون` | `tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol.find_current_attached_session` | دالة |
| `تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول_سيسيون_يكسيستس` | `tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol.session_exists` | دالة |
| `تموكسب_وركسباك_بويلدير_ريجيستري_افيلابل_بويلديرس` | `tmuxp.workspace.builder.registry.available_builders` | دالة |
| `تموكسب_وركسباك_بويلدير_ريجيستري_بريبينديد_سيس_مسار` | `tmuxp.workspace.builder.registry.prepended_sys_path` | دالة |
| `تموكسب_وركسباك_بويلدير_ريجيستري_ريسولف_بويلدير_باثس` | `tmuxp.workspace.builder.registry.resolve_builder_paths` | دالة |
| `تموكسب_وركسباك_بويلدير_ريجيستري_ريسولف_بويلدير_كلاس` | `tmuxp.workspace.builder.registry.resolve_builder_class` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_جلب_افتراضي_روس` | `tmuxp.workspace.builder.classic.get_default_rows` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_جلب_افتراضي_كولومنس` | `tmuxp.workspace.builder.classic.get_default_columns` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_أول_نافذة_باس` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.first_window_pass` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_إعداد_بعد_نافذة` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.config_after_window` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_بويلد` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.build` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_تكرار_إنشاء_بانيس` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.iter_create_panes` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_تكرار_إنشاء_نوافذ` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.iter_create_windows` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_جد_كورينت_اتاتشيد_سيسيون` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.find_current_attached_session` | دالة |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_سيسيون_يكسيستس` | `tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.session_exists` | دالة |
| `تموكسب_وركسباك_خيارات_بان_ريدينيس` | `tmuxp.workspace.options.PaneReadiness` | دالة |
| `تموكسب_وركسباك_خيارات_بان_ريدينيس_فروم_إعداد` | `tmuxp.workspace.options.PaneReadiness.from_config` | دالة |
| `تموكسب_وركسباك_خيارات_ريسولف_سيسيون_شيل` | `tmuxp.workspace.options.resolve_session_shell` | دالة |
| `تموكسب_وركسباك_خيارات_شيل_هل_زش` | `tmuxp.workspace.options.shell_is_zsh` | دالة |
| `تموكسب_وركسباك_خيارات_وركسباك_بويلدير_خيارات` | `tmuxp.workspace.options.WorkspaceBuilderOptions` | دالة |
| `تموكسب_وركسباك_خيارات_وركسباك_بويلدير_خيارات_فروم_إعداد` | `tmuxp.workspace.options.WorkspaceBuilderOptions.from_config` | دالة |
| `تموكسب_وركسباك_فاليداتيون_ستشيما_فاليداتيون_خطأ` | `tmuxp.workspace.validation.SchemaValidationError` | دالة |
| `تموكسب_وركسباك_فاليداتيون_سيسيون_اسم_ميسينج_فاليداتيون_خطأ` | `tmuxp.workspace.validation.SessionNameMissingValidationError` | دالة |
| `تموكسب_وركسباك_فاليداتيون_فاليدات_ستشيما` | `tmuxp.workspace.validation.validate_schema` | دالة |
| `تموكسب_وركسباك_فاليداتيون_نافذة_اسم_ميسينج_فاليداتيون_خطأ` | `tmuxp.workspace.validation.WindowNameMissingValidationError` | دالة |
| `تموكسب_وركسباك_فاليداتيون_نافذة_قائمة_ميسينج_فاليداتيون_خطأ` | `tmuxp.workspace.validation.WindowListMissingValidationError` | دالة |
| `تموكسب_وركسباك_فاليداتيون_ينفاليد_بلوجينس_فاليداتيون_خطأ` | `tmuxp.workspace.validation.InvalidPluginsValidationError` | دالة |
| `تموكسب_وركسباك_فريزير_فريز` | `tmuxp.workspace.freezer.freeze` | دالة |
| `تموكسب_وركسباك_فريزير_ينلين` | `tmuxp.workspace.freezer.inline` | دالة |
| `تموكسب_وركسباك_فينديرس_جد_لوكال_وركسباك_فيليس` | `tmuxp.workspace.finders.find_local_workspace_files` | دالة |
| `تموكسب_وركسباك_فينديرس_جد_وركسباك_ملف` | `tmuxp.workspace.finders.find_workspace_file` | دالة |
| `تموكسب_وركسباك_فينديرس_جلب_وركسباك_دير` | `tmuxp.workspace.finders.get_workspace_dir` | دالة |
| `تموكسب_وركسباك_فينديرس_جلب_وركسباك_دير_كانديداتيس` | `tmuxp.workspace.finders.get_workspace_dir_candidates` | دالة |
| `تموكسب_وركسباك_فينديرس_هل_بور_اسم` | `tmuxp.workspace.finders.is_pure_name` | دالة |
| `تموكسب_وركسباك_فينديرس_هل_وركسباك_ملف` | `tmuxp.workspace.finders.is_workspace_file` | دالة |
| `تموكسب_وركسباك_فينديرس_ين_دير` | `tmuxp.workspace.finders.in_dir` | دالة |
| `تموكسب_وركسباك_فينديرس_ين_كود` | `tmuxp.workspace.finders.in_cwd` | دالة |
| `تموكسب_وركسباك_لودير_تريكل` | `tmuxp.workspace.loader.trickle` | دالة |
| `تموكسب_وركسباك_لودير_يكسباند` | `tmuxp.workspace.loader.expand` | دالة |
| `تموكسب_وركسباك_لودير_يكسباند_كمد` | `tmuxp.workspace.loader.expand_cmd` | دالة |
| `تموكسب_وركسباك_لودير_يكسباندشيل` | `tmuxp.workspace.loader.expandshell` | دالة |
| `تموكسب_وركسباك_يمبورتيرس_يمبورت_تموكسيناتور` | `tmuxp.workspace.importers.import_tmuxinator` | دالة |
| `تموكسب_وركسباك_يمبورتيرس_يمبورت_تيموسيل` | `tmuxp.workspace.importers.import_teamocil` | دالة |
| `تموكسب_يكسك_اكتيف_سيسيون_ميسينج_وركسباك_استثناء` | `tmuxp.exc.ActiveSessionMissingWorkspaceException` | دالة |
| `تموكسب_يكسك_بان_نوت_فاوند` | `tmuxp.exc.PaneNotFound` | دالة |
| `تموكسب_يكسك_تموكسب_استثناء` | `tmuxp.exc.TmuxpException` | دالة |
| `تموكسب_يكسك_تموكسب_بلوجين_استثناء` | `tmuxp.exc.TmuxpPluginException` | دالة |
| `تموكسب_يكسك_سيسيون_ميسينج_وركسباك_استثناء` | `tmuxp.exc.SessionMissingWorkspaceException` | دالة |
| `تموكسب_يكسك_سيسيون_نوت_فاوند` | `tmuxp.exc.SessionNotFound` | دالة |
| `تموكسب_يكسك_قبل_حمّل_سكريبت_خطأ` | `tmuxp.exc.BeforeLoadScriptError` | دالة |
| `تموكسب_يكسك_قبل_حمّل_سكريبت_نوت_يكسيستس` | `tmuxp.exc.BeforeLoadScriptNotExists` | دالة |
| `تموكسب_يكسك_نافذة_نوت_فاوند` | `tmuxp.exc.WindowNotFound` | دالة |
| `تموكسب_يكسك_وركسباك_بويلدير_خطأ` | `tmuxp.exc.WorkspaceBuilderError` | دالة |
| `تموكسب_يكسك_وركسباك_بويلدير_مسار_خطأ` | `tmuxp.exc.WorkspaceBuilderPathError` | دالة |
| `تموكسب_يكسك_وركسباك_بويلدير_نوت_فاوند` | `tmuxp.exc.WorkspaceBuilderNotFound` | دالة |
| `تموكسب_يكسك_وركسباك_بويلدير_يمبورت_خطأ` | `tmuxp.exc.WorkspaceBuilderImportError` | دالة |
| `تموكسب_يكسك_وركسباك_خطأ` | `tmuxp.exc.WorkspaceError` | دالة |
| `تموكسب_يكسك_يمبتي_وركسباك_استثناء` | `tmuxp.exc.EmptyWorkspaceException` | دالة |
| `تموكسب_يكسك_ينفاليد_وركسباك_بويلدير` | `tmuxp.exc.InvalidWorkspaceBuilder` | دالة |
| `تموكسب_يكسك_ينفاليد_وركسباك_بويلدير_خيار` | `tmuxp.exc.InvalidWorkspaceBuilderOption` | دالة |
| `تموكسب_بلوجين_TMUXP_MIN_فيرسيون` | `tmuxp.plugin.TMUXP_MIN_VERSION` | ثابت |
| `تموكسب_بلوجين_TMUX_MIN_فيرسيون` | `tmuxp.plugin.TMUX_MIN_VERSION` | ثابت |
| `تموكسب_بلوجين_ليبتموكس_MIN_فيرسيون` | `tmuxp.plugin.LIBTMUX_MIN_VERSION` | ثابت |
| `تموكسب_كلي_CLI_ديسكريبتيون` | `tmuxp.cli.CLI_DESCRIPTION` | ثابت |
| `تموكسب_كلي_DEBUG_INFO_ديسكريبتيون` | `tmuxp.cli.DEBUG_INFO_DESCRIPTION` | ثابت |
| `تموكسب_كلي_EDIT_ديسكريبتيون` | `tmuxp.cli.EDIT_DESCRIPTION` | ثابت |
| `تموكسب_كلي_LOAD_ديسكريبتيون` | `tmuxp.cli.LOAD_DESCRIPTION` | ثابت |
| `تموكسب_كلي_LS_ديسكريبتيون` | `tmuxp.cli.LS_DESCRIPTION` | ثابت |
| `تموكسب_كلي_SHELL_ديسكريبتيون` | `tmuxp.cli.SHELL_DESCRIPTION` | ثابت |
| `تموكسب_كلي_حمّل_LOAD_ديسكريبتيون` | `tmuxp.cli.load.LOAD_DESCRIPTION` | ثابت |
| `تموكسب_كلي_حمّل_افتراضي_اوتبوت_LINES` | `tmuxp.cli.load.DEFAULT_OUTPUT_LINES` | ثابت |
| `تموكسب_كلي_حمّل_سوكسيس_تيمبلات` | `tmuxp.cli.load.SUCCESS_TEMPLATE` | ثابت |
| `تموكسب_كلي_ديبوج_معلومات_DEBUG_INFO_ديسكريبتيون` | `tmuxp.cli.debug_info.DEBUG_INFO_DESCRIPTION` | ثابت |
| `تموكسب_كلي_سيرتش_ديسكريبتيون` | `tmuxp.cli.SEARCH_DESCRIPTION` | ثابت |
| `تموكسب_كلي_سيرتش_سيرتش_ديسكريبتيون` | `tmuxp.cli.search.SEARCH_DESCRIPTION` | ثابت |
| `تموكسب_كلي_شيل_PY3` | `tmuxp.cli.shell.PY3` | ثابت |
| `تموكسب_كلي_شيل_SHELL_ديسكريبتيون` | `tmuxp.cli.shell.SHELL_DESCRIPTION` | ثابت |
| `تموكسب_كلي_شيل_بيمينور` | `tmuxp.cli.shell.PYMINOR` | ثابت |
| `تموكسب_كلي_فريز_ديسكريبتيون` | `tmuxp.cli.FREEZE_DESCRIPTION` | ثابت |
| `تموكسب_كلي_فريز_فريز_ديسكريبتيون` | `tmuxp.cli.freeze.FREEZE_DESCRIPTION` | ثابت |
| `تموكسب_كلي_كونفيرت_ديسكريبتيون` | `tmuxp.cli.CONVERT_DESCRIPTION` | ثابت |
| `تموكسب_كلي_كونفيرت_كونفيرت_ديسكريبتيون` | `tmuxp.cli.convert.CONVERT_DESCRIPTION` | ثابت |
| `تموكسب_كلي_لس_LS_ديسكريبتيون` | `tmuxp.cli.ls.LS_DESCRIPTION` | ثابت |
| `تموكسب_كلي_يديت_EDIT_ديسكريبتيون` | `tmuxp.cli.edit.EDIT_DESCRIPTION` | ثابت |
| `تموكسب_كلي_يمبورت_إعداد_يمبورت_ديسكريبتيون` | `tmuxp.cli.import_config.IMPORT_DESCRIPTION` | ثابت |
| `تموكسب_كلي_يمبورت_ديسكريبتيون` | `tmuxp.cli.IMPORT_DESCRIPTION` | ثابت |
| `تموكسب_وتيل_PY2` | `tmuxp.util.PY2` | ثابت |
| `تموكسب_وركسباك_بويلدير_ريجيستري_وركسباك_بويلديرس_GROUP` | `tmuxp.workspace.builder.registry.WORKSPACE_BUILDERS_GROUP` | ثابت |
| `تموكسب_وركسباك_بويلدير_كلاسيك_ROWS_فالباك` | `tmuxp.workspace.builder.classic.ROWS_FALLBACK` | ثابت |
| `تموكسب_وركسباك_بويلدير_كلاسيك_كولومنس_فالباك` | `tmuxp.workspace.builder.classic.COLUMNS_FALLBACK` | ثابت |
| `تموكسب_وركسباك_بويلدير_وركسباك_بويلديرس_GROUP` | `tmuxp.workspace.builder.WORKSPACE_BUILDERS_GROUP` | ثابت |
