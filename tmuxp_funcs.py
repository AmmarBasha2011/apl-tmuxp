"""مولّد تلقائياً — مكتبة tmuxp لـ APL.

مكتبة tmuxp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tmuxp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TMUXP_FUNCS = {
    "تموكسب_بلوجين_إعداد": "tmuxp.plugin.Config",
    "تموكسب_بلوجين_تموكسب_بلوجين": "tmuxp.plugin.TmuxpPlugin",
    "تموكسب_بلوجين_تموكسب_بلوجين_بعد_نافذة_فينيشيد": "tmuxp.plugin.TmuxpPlugin.after_window_finished",
    "تموكسب_بلوجين_تموكسب_بلوجين_ريتاتش": "tmuxp.plugin.TmuxpPlugin.reattach",
    "تموكسب_بلوجين_تموكسب_بلوجين_عند_نافذة_إنشاء": "tmuxp.plugin.TmuxpPlugin.on_window_create",
    "تموكسب_بلوجين_تموكسب_بلوجين_قبل_سكريبت": "tmuxp.plugin.TmuxpPlugin.before_script",
    "تموكسب_بلوجين_تموكسب_بلوجين_قبل_وركسباك_بويلدير": "tmuxp.plugin.TmuxpPlugin.before_workspace_builder",
    "تموكسب_بلوجين_سيتوب_بلوجين_إعداد": "tmuxp.plugin.setup_plugin_config",
    "تموكسب_بلوجين_فاليدات_بلوجين_إعداد": "tmuxp.plugin.validate_plugin_config",
    "تموكسب_سجل_تموكسب_لوجير_ادابتير": "tmuxp.log.TmuxpLoggerAdapter",
    "تموكسب_سجل_تموكسب_لوجير_ادابتير_بروسيس": "tmuxp.log.TmuxpLoggerAdapter.process",
    "تموكسب_سجل_تموكسب_يتشو": "tmuxp.log.tmuxp_echo",
    "تموكسب_سجل_ديبوج_سجل_تيمبلات": "tmuxp.log.debug_log_template",
    "تموكسب_سجل_ديبوج_سجل_فورماتير": "tmuxp.log.DebugLogFormatter",
    "تموكسب_سجل_ديبوج_سجل_فورماتير_تيمبلات": "tmuxp.log.DebugLogFormatter.template",
    "تموكسب_سجل_سجل_فورماتير": "tmuxp.log.LogFormatter",
    "تموكسب_سجل_سجل_فورماتير_تيمبلات": "tmuxp.log.LogFormatter.template",
    "تموكسب_سجل_سجل_فورماتير_فورمات": "tmuxp.log.LogFormatter.format",
    "تموكسب_سجل_سيتوب_سجل_ملف": "tmuxp.log.setup_log_file",
    "تموكسب_سجل_سيتوب_لوجير": "tmuxp.log.setup_logger",
    "تموكسب_سجل_ضبط_ستيل": "tmuxp.log.set_style",
    "تموكسب_شيل_جلب_بتبيثون": "tmuxp.shell.get_ptpython",
    "تموكسب_شيل_جلب_بتيبيثون": "tmuxp.shell.get_ptipython",
    "تموكسب_شيل_جلب_بيثون": "tmuxp.shell.get_bpython",
    "تموكسب_شيل_جلب_كود": "tmuxp.shell.get_code",
    "تموكسب_شيل_جلب_لاونتش_ارجس": "tmuxp.shell.get_launch_args",
    "تموكسب_شيل_جلب_يبيثون": "tmuxp.shell.get_ipython",
    "تموكسب_شيل_جلب_يبيثون_ارجومينتس": "tmuxp.shell.get_ipython_arguments",
    "تموكسب_شيل_ديتيكت_بيست_شيل": "tmuxp.shell.detect_best_shell",
    "تموكسب_شيل_لاونتش": "tmuxp.shell.launch",
    "تموكسب_شيل_يملك_بتبيثون": "tmuxp.shell.has_ptpython",
    "تموكسب_شيل_يملك_بتيبيثون": "tmuxp.shell.has_ptipython",
    "تموكسب_شيل_يملك_بيثون": "tmuxp.shell.has_bpython",
    "تموكسب_شيل_يملك_يبيثون": "tmuxp.shell.has_ipython",
    "تموكسب_كلي_CLI_ناميسباك": "tmuxp.cli.CLINamespace",
    "تموكسب_كلي_إنشاء_بارسير": "tmuxp.cli.create_parser",
    "تموكسب_كلي_حمّل_CLI_حمّل_ناميسباك": "tmuxp.cli.load.CLILoadNamespace",
    "تموكسب_كلي_حمّل_إنشاء_حمّل_سوبارسير": "tmuxp.cli.load.create_load_subparser",
    "تموكسب_كلي_حمّل_حمّل_بلوجينس": "tmuxp.cli.load.load_plugins",
    "تموكسب_كلي_حمّل_حمّل_وركسباك": "tmuxp.cli.load.load_workspace",
    "تموكسب_كلي_حمّل_كوماند_حمّل": "tmuxp.cli.load.command_load",
    "تموكسب_كلي_ديبوج_معلومات_CLI_ديبوج_معلومات_ناميسباك": "tmuxp.cli.debug_info.CLIDebugInfoNamespace",
    "تموكسب_كلي_ديبوج_معلومات_إنشاء_ديبوج_معلومات_سوبارسير": "tmuxp.cli.debug_info.create_debug_info_subparser",
    "تموكسب_كلي_ديبوج_معلومات_كوماند_ديبوج_معلومات": "tmuxp.cli.debug_info.command_debug_info",
    "تموكسب_كلي_ستارتوب": "tmuxp.cli.startup",
    "تموكسب_كلي_سيرتش_CLI_سيرتش_ناميسباك": "tmuxp.cli.search.CLISearchNamespace",
    "تموكسب_كلي_سيرتش_إنشاء_سيرتش_سوبارسير": "tmuxp.cli.search.create_search_subparser",
    "تموكسب_كلي_سيرتش_بارس_كويري_تيرمس": "tmuxp.cli.search.parse_query_terms",
    "تموكسب_كلي_سيرتش_جد_سيرتش_مطابقات": "tmuxp.cli.search.find_search_matches",
    "تموكسب_كلي_سيرتش_سيرتش_باتيرن": "tmuxp.cli.search.SearchPattern",
    "تموكسب_كلي_سيرتش_سيرتش_توكين": "tmuxp.cli.search.SearchToken",
    "تموكسب_كلي_سيرتش_كوماند_سيرتش": "tmuxp.cli.search.command_search",
    "تموكسب_كلي_سيرتش_كومبيل_سيرتش_باتيرنس": "tmuxp.cli.search.compile_search_patterns",
    "تموكسب_كلي_سيرتش_نورماليز_فيلدس": "tmuxp.cli.search.normalize_fields",
    "تموكسب_كلي_سيرتش_هيغليغت_مطابقات": "tmuxp.cli.search.highlight_matches",
    "تموكسب_كلي_سيرتش_وركسباك_سيرتش_نتيجة": "tmuxp.cli.search.WorkspaceSearchResult",
    "تموكسب_كلي_سيرتش_وركسباك_فيلدس": "tmuxp.cli.search.WorkspaceFields",
    "تموكسب_كلي_سيرتش_يفالوات_طابق": "tmuxp.cli.search.evaluate_match",
    "تموكسب_كلي_سيرتش_يكستراكت_وركسباك_فيلدس": "tmuxp.cli.search.extract_workspace_fields",
    "تموكسب_كلي_سيرتش_ينفاليد_فيلد_خطأ": "tmuxp.cli.search.InvalidFieldError",
    "تموكسب_كلي_شيل_CLI_شيل_ناميسباك": "tmuxp.cli.shell.CLIShellNamespace",
    "تموكسب_كلي_شيل_إنشاء_شيل_سوبارسير": "tmuxp.cli.shell.create_shell_subparser",
    "تموكسب_كلي_شيل_كوماند_شيل": "tmuxp.cli.shell.command_shell",
    "تموكسب_كلي_فريز_CLI_فريز_ناميسباك": "tmuxp.cli.freeze.CLIFreezeNamespace",
    "تموكسب_كلي_فريز_إنشاء_فريز_سوبارسير": "tmuxp.cli.freeze.create_freeze_subparser",
    "تموكسب_كلي_فريز_كوماند_فريز": "tmuxp.cli.freeze.command_freeze",
    "تموكسب_كلي_كلي": "tmuxp.cli.cli",
    "تموكسب_كلي_كونفيرت_إنشاء_كونفيرت_سوبارسير": "tmuxp.cli.convert.create_convert_subparser",
    "تموكسب_كلي_كونفيرت_كوماند_كونفيرت": "tmuxp.cli.convert.command_convert",
    "تموكسب_كلي_كونفيرت_كونفيرت_ونكنون_ملف_نوع": "tmuxp.cli.convert.ConvertUnknownFileType",
    "تموكسب_كلي_لس_CLI_لس_ناميسباك": "tmuxp.cli.ls.CLILsNamespace",
    "تموكسب_كلي_لس_إنشاء_لس_سوبارسير": "tmuxp.cli.ls.create_ls_subparser",
    "تموكسب_كلي_لس_كوماند_لس": "tmuxp.cli.ls.command_ls",
    "تموكسب_كلي_لس_وركسباك_معلومات": "tmuxp.cli.ls.WorkspaceInfo",
    "تموكسب_كلي_وتيلس_برومبت": "tmuxp.cli.utils.prompt",
    "تموكسب_كلي_وتيلس_برومبت_تشويسيس": "tmuxp.cli.utils.prompt_choices",
    "تموكسب_كلي_وتيلس_برومبت_منطقي": "tmuxp.cli.utils.prompt_bool",
    "تموكسب_كلي_وتيلس_برومبت_يس_نو": "tmuxp.cli.utils.prompt_yes_no",
    "تموكسب_كلي_يديت_إنشاء_يديت_سوبارسير": "tmuxp.cli.edit.create_edit_subparser",
    "تموكسب_كلي_يديت_كوماند_يديت": "tmuxp.cli.edit.command_edit",
    "تموكسب_كلي_يمبورت_إعداد_إنشاء_يمبورت_سوبارسير": "tmuxp.cli.import_config.create_import_subparser",
    "تموكسب_كلي_يمبورت_إعداد_جلب_تموكسيناتور_دير": "tmuxp.cli.import_config.get_tmuxinator_dir",
    "تموكسب_كلي_يمبورت_إعداد_جلب_تيموسيل_دير": "tmuxp.cli.import_config.get_teamocil_dir",
    "تموكسب_كلي_يمبورت_إعداد_كوماند_يمبورت": "tmuxp.cli.import_config.command_import",
    "تموكسب_كلي_يمبورت_إعداد_كوماند_يمبورت_تموكسيناتور": "tmuxp.cli.import_config.command_import_tmuxinator",
    "تموكسب_كلي_يمبورت_إعداد_كوماند_يمبورت_تيموسيل": "tmuxp.cli.import_config.command_import_teamocil",
    "تموكسب_كلي_يمبورت_إعداد_يمبورت_إعداد": "tmuxp.cli.import_config.import_config",
    "تموكسب_كلي_يمبورت_إعداد_يمبورت_إعداد_فن": "tmuxp.cli.import_config.ImportConfigFn",
    "تموكسب_وتيل_جلب_بان": "tmuxp.util.get_pane",
    "تموكسب_وتيل_جلب_سيسيون": "tmuxp.util.get_session",
    "تموكسب_وتيل_جلب_كورينت_بان": "tmuxp.util.get_current_pane",
    "تموكسب_وتيل_جلب_نافذة": "tmuxp.util.get_window",
    "تموكسب_وتيل_شغّل_قبل_سكريبت": "tmuxp.util.run_before_script",
    "تموكسب_وتيل_وه_مي_زش_اوتو_تيتل": "tmuxp.util.oh_my_zsh_auto_title",
    "تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول": "tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol",
    "تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول_بويلد": "tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol.build",
    "تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول_جد_كورينت_اتاتشيد_سيسيون": "tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol.find_current_attached_session",
    "تموكسب_وركسباك_بويلدير_بروتوكول_وركسباك_بويلدير_بروتوكول_سيسيون_يكسيستس": "tmuxp.workspace.builder.protocol.WorkspaceBuilderProtocol.session_exists",
    "تموكسب_وركسباك_بويلدير_ريجيستري_افيلابل_بويلديرس": "tmuxp.workspace.builder.registry.available_builders",
    "تموكسب_وركسباك_بويلدير_ريجيستري_بريبينديد_سيس_مسار": "tmuxp.workspace.builder.registry.prepended_sys_path",
    "تموكسب_وركسباك_بويلدير_ريجيستري_ريسولف_بويلدير_باثس": "tmuxp.workspace.builder.registry.resolve_builder_paths",
    "تموكسب_وركسباك_بويلدير_ريجيستري_ريسولف_بويلدير_كلاس": "tmuxp.workspace.builder.registry.resolve_builder_class",
    "تموكسب_وركسباك_بويلدير_كلاسيك_جلب_افتراضي_روس": "tmuxp.workspace.builder.classic.get_default_rows",
    "تموكسب_وركسباك_بويلدير_كلاسيك_جلب_افتراضي_كولومنس": "tmuxp.workspace.builder.classic.get_default_columns",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_أول_نافذة_باس": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.first_window_pass",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_إعداد_بعد_نافذة": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.config_after_window",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_بويلد": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.build",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_تكرار_إنشاء_بانيس": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.iter_create_panes",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_تكرار_إنشاء_نوافذ": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.iter_create_windows",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_جد_كورينت_اتاتشيد_سيسيون": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.find_current_attached_session",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كلاسيك_وركسباك_بويلدير_سيسيون_يكسيستس": "tmuxp.workspace.builder.classic.ClassicWorkspaceBuilder.session_exists",
    "تموكسب_وركسباك_خيارات_بان_ريدينيس": "tmuxp.workspace.options.PaneReadiness",
    "تموكسب_وركسباك_خيارات_بان_ريدينيس_فروم_إعداد": "tmuxp.workspace.options.PaneReadiness.from_config",
    "تموكسب_وركسباك_خيارات_ريسولف_سيسيون_شيل": "tmuxp.workspace.options.resolve_session_shell",
    "تموكسب_وركسباك_خيارات_شيل_هل_زش": "tmuxp.workspace.options.shell_is_zsh",
    "تموكسب_وركسباك_خيارات_وركسباك_بويلدير_خيارات": "tmuxp.workspace.options.WorkspaceBuilderOptions",
    "تموكسب_وركسباك_خيارات_وركسباك_بويلدير_خيارات_فروم_إعداد": "tmuxp.workspace.options.WorkspaceBuilderOptions.from_config",
    "تموكسب_وركسباك_فاليداتيون_ستشيما_فاليداتيون_خطأ": "tmuxp.workspace.validation.SchemaValidationError",
    "تموكسب_وركسباك_فاليداتيون_سيسيون_اسم_ميسينج_فاليداتيون_خطأ": "tmuxp.workspace.validation.SessionNameMissingValidationError",
    "تموكسب_وركسباك_فاليداتيون_فاليدات_ستشيما": "tmuxp.workspace.validation.validate_schema",
    "تموكسب_وركسباك_فاليداتيون_نافذة_اسم_ميسينج_فاليداتيون_خطأ": "tmuxp.workspace.validation.WindowNameMissingValidationError",
    "تموكسب_وركسباك_فاليداتيون_نافذة_قائمة_ميسينج_فاليداتيون_خطأ": "tmuxp.workspace.validation.WindowListMissingValidationError",
    "تموكسب_وركسباك_فاليداتيون_ينفاليد_بلوجينس_فاليداتيون_خطأ": "tmuxp.workspace.validation.InvalidPluginsValidationError",
    "تموكسب_وركسباك_فريزير_فريز": "tmuxp.workspace.freezer.freeze",
    "تموكسب_وركسباك_فريزير_ينلين": "tmuxp.workspace.freezer.inline",
    "تموكسب_وركسباك_فينديرس_جد_لوكال_وركسباك_فيليس": "tmuxp.workspace.finders.find_local_workspace_files",
    "تموكسب_وركسباك_فينديرس_جد_وركسباك_ملف": "tmuxp.workspace.finders.find_workspace_file",
    "تموكسب_وركسباك_فينديرس_جلب_وركسباك_دير": "tmuxp.workspace.finders.get_workspace_dir",
    "تموكسب_وركسباك_فينديرس_جلب_وركسباك_دير_كانديداتيس": "tmuxp.workspace.finders.get_workspace_dir_candidates",
    "تموكسب_وركسباك_فينديرس_هل_بور_اسم": "tmuxp.workspace.finders.is_pure_name",
    "تموكسب_وركسباك_فينديرس_هل_وركسباك_ملف": "tmuxp.workspace.finders.is_workspace_file",
    "تموكسب_وركسباك_فينديرس_ين_دير": "tmuxp.workspace.finders.in_dir",
    "تموكسب_وركسباك_فينديرس_ين_كود": "tmuxp.workspace.finders.in_cwd",
    "تموكسب_وركسباك_لودير_تريكل": "tmuxp.workspace.loader.trickle",
    "تموكسب_وركسباك_لودير_يكسباند": "tmuxp.workspace.loader.expand",
    "تموكسب_وركسباك_لودير_يكسباند_كمد": "tmuxp.workspace.loader.expand_cmd",
    "تموكسب_وركسباك_لودير_يكسباندشيل": "tmuxp.workspace.loader.expandshell",
    "تموكسب_وركسباك_يمبورتيرس_يمبورت_تموكسيناتور": "tmuxp.workspace.importers.import_tmuxinator",
    "تموكسب_وركسباك_يمبورتيرس_يمبورت_تيموسيل": "tmuxp.workspace.importers.import_teamocil",
    "تموكسب_يكسك_اكتيف_سيسيون_ميسينج_وركسباك_استثناء": "tmuxp.exc.ActiveSessionMissingWorkspaceException",
    "تموكسب_يكسك_بان_نوت_فاوند": "tmuxp.exc.PaneNotFound",
    "تموكسب_يكسك_تموكسب_استثناء": "tmuxp.exc.TmuxpException",
    "تموكسب_يكسك_تموكسب_بلوجين_استثناء": "tmuxp.exc.TmuxpPluginException",
    "تموكسب_يكسك_سيسيون_ميسينج_وركسباك_استثناء": "tmuxp.exc.SessionMissingWorkspaceException",
    "تموكسب_يكسك_سيسيون_نوت_فاوند": "tmuxp.exc.SessionNotFound",
    "تموكسب_يكسك_قبل_حمّل_سكريبت_خطأ": "tmuxp.exc.BeforeLoadScriptError",
    "تموكسب_يكسك_قبل_حمّل_سكريبت_نوت_يكسيستس": "tmuxp.exc.BeforeLoadScriptNotExists",
    "تموكسب_يكسك_نافذة_نوت_فاوند": "tmuxp.exc.WindowNotFound",
    "تموكسب_يكسك_وركسباك_بويلدير_خطأ": "tmuxp.exc.WorkspaceBuilderError",
    "تموكسب_يكسك_وركسباك_بويلدير_مسار_خطأ": "tmuxp.exc.WorkspaceBuilderPathError",
    "تموكسب_يكسك_وركسباك_بويلدير_نوت_فاوند": "tmuxp.exc.WorkspaceBuilderNotFound",
    "تموكسب_يكسك_وركسباك_بويلدير_يمبورت_خطأ": "tmuxp.exc.WorkspaceBuilderImportError",
    "تموكسب_يكسك_وركسباك_خطأ": "tmuxp.exc.WorkspaceError",
    "تموكسب_يكسك_يمبتي_وركسباك_استثناء": "tmuxp.exc.EmptyWorkspaceException",
    "تموكسب_يكسك_ينفاليد_وركسباك_بويلدير": "tmuxp.exc.InvalidWorkspaceBuilder",
    "تموكسب_يكسك_ينفاليد_وركسباك_بويلدير_خيار": "tmuxp.exc.InvalidWorkspaceBuilderOption",
}

TMUXP_CONSTS = {
    "تموكسب_بلوجين_TMUXP_MIN_فيرسيون": "tmuxp.plugin.TMUXP_MIN_VERSION",
    "تموكسب_بلوجين_TMUX_MIN_فيرسيون": "tmuxp.plugin.TMUX_MIN_VERSION",
    "تموكسب_بلوجين_ليبتموكس_MIN_فيرسيون": "tmuxp.plugin.LIBTMUX_MIN_VERSION",
    "تموكسب_كلي_CLI_ديسكريبتيون": "tmuxp.cli.CLI_DESCRIPTION",
    "تموكسب_كلي_DEBUG_INFO_ديسكريبتيون": "tmuxp.cli.DEBUG_INFO_DESCRIPTION",
    "تموكسب_كلي_EDIT_ديسكريبتيون": "tmuxp.cli.EDIT_DESCRIPTION",
    "تموكسب_كلي_LOAD_ديسكريبتيون": "tmuxp.cli.LOAD_DESCRIPTION",
    "تموكسب_كلي_LS_ديسكريبتيون": "tmuxp.cli.LS_DESCRIPTION",
    "تموكسب_كلي_SHELL_ديسكريبتيون": "tmuxp.cli.SHELL_DESCRIPTION",
    "تموكسب_كلي_حمّل_LOAD_ديسكريبتيون": "tmuxp.cli.load.LOAD_DESCRIPTION",
    "تموكسب_كلي_حمّل_افتراضي_اوتبوت_LINES": "tmuxp.cli.load.DEFAULT_OUTPUT_LINES",
    "تموكسب_كلي_حمّل_سوكسيس_تيمبلات": "tmuxp.cli.load.SUCCESS_TEMPLATE",
    "تموكسب_كلي_ديبوج_معلومات_DEBUG_INFO_ديسكريبتيون": "tmuxp.cli.debug_info.DEBUG_INFO_DESCRIPTION",
    "تموكسب_كلي_سيرتش_ديسكريبتيون": "tmuxp.cli.SEARCH_DESCRIPTION",
    "تموكسب_كلي_سيرتش_سيرتش_ديسكريبتيون": "tmuxp.cli.search.SEARCH_DESCRIPTION",
    "تموكسب_كلي_شيل_PY3": "tmuxp.cli.shell.PY3",
    "تموكسب_كلي_شيل_SHELL_ديسكريبتيون": "tmuxp.cli.shell.SHELL_DESCRIPTION",
    "تموكسب_كلي_شيل_بيمينور": "tmuxp.cli.shell.PYMINOR",
    "تموكسب_كلي_فريز_ديسكريبتيون": "tmuxp.cli.FREEZE_DESCRIPTION",
    "تموكسب_كلي_فريز_فريز_ديسكريبتيون": "tmuxp.cli.freeze.FREEZE_DESCRIPTION",
    "تموكسب_كلي_كونفيرت_ديسكريبتيون": "tmuxp.cli.CONVERT_DESCRIPTION",
    "تموكسب_كلي_كونفيرت_كونفيرت_ديسكريبتيون": "tmuxp.cli.convert.CONVERT_DESCRIPTION",
    "تموكسب_كلي_لس_LS_ديسكريبتيون": "tmuxp.cli.ls.LS_DESCRIPTION",
    "تموكسب_كلي_يديت_EDIT_ديسكريبتيون": "tmuxp.cli.edit.EDIT_DESCRIPTION",
    "تموكسب_كلي_يمبورت_إعداد_يمبورت_ديسكريبتيون": "tmuxp.cli.import_config.IMPORT_DESCRIPTION",
    "تموكسب_كلي_يمبورت_ديسكريبتيون": "tmuxp.cli.IMPORT_DESCRIPTION",
    "تموكسب_وتيل_PY2": "tmuxp.util.PY2",
    "تموكسب_وركسباك_بويلدير_ريجيستري_وركسباك_بويلديرس_GROUP": "tmuxp.workspace.builder.registry.WORKSPACE_BUILDERS_GROUP",
    "تموكسب_وركسباك_بويلدير_كلاسيك_ROWS_فالباك": "tmuxp.workspace.builder.classic.ROWS_FALLBACK",
    "تموكسب_وركسباك_بويلدير_كلاسيك_كولومنس_فالباك": "tmuxp.workspace.builder.classic.COLUMNS_FALLBACK",
    "تموكسب_وركسباك_بويلدير_وركسباك_بويلديرس_GROUP": "tmuxp.workspace.builder.WORKSPACE_BUILDERS_GROUP",
}

IMPORT_MODULES = ['tmuxp', 'tmuxp.cli', 'tmuxp.cli.convert', 'tmuxp.cli.debug_info', 'tmuxp.cli.edit', 'tmuxp.cli.freeze', 'tmuxp.cli.import_config', 'tmuxp.cli.load', 'tmuxp.cli.ls', 'tmuxp.cli.search', 'tmuxp.cli.shell', 'tmuxp.cli.utils', 'tmuxp.exc', 'tmuxp.log', 'tmuxp.plugin', 'tmuxp.shell', 'tmuxp.util', 'tmuxp.workspace.builder', 'tmuxp.workspace.builder.classic', 'tmuxp.workspace.builder.protocol', 'tmuxp.workspace.builder.registry', 'tmuxp.workspace.finders', 'tmuxp.workspace.freezer', 'tmuxp.workspace.importers', 'tmuxp.workspace.loader', 'tmuxp.workspace.options', 'tmuxp.workspace.validation']
IMPORT_CHECK = r"(?<![\w.])(?:tmuxp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TMUXP_HELP = [
    "# tmuxp - مكتبة tmuxp للغة APL",
]

_TMUXP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tmuxp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TMUXP_CONSTS:
        return TMUXP_CONSTS[word]
    if word in TMUXP_FUNCS:
        return TMUXP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TMUXP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TMUXP_TOKEN.sub(_tmuxp_replace, text)
