"""مولّد تلقائياً — مكتبة pycytominer لـ APL.

مكتبة pycytominer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycytominer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCYTOMINER_FUNCS = {
    "بيسيتومينير_سيتو_وتيلس_انداتا_وتيلس_اقرأ_انداتا": "pycytominer.cyto_utils.anndata_utils.read_anndata",
    "بيسيتومينير_سيتو_وتيلس_انداتا_وتيلس_اكتب_انداتا": "pycytominer.cyto_utils.anndata_utils.write_anndata",
    "بيسيتومينير_سيتو_وتيلس_انداتا_وتيلس_ان_بيانات_ليك": "pycytominer.cyto_utils.anndata_utils.AnnDataLike",
    "بيسيتومينير_سيتو_وتيلس_انداتا_وتيلس_هل_انداتا": "pycytominer.cyto_utils.anndata_utils.is_anndata",
    "بيسيتومينير_سيتو_وتيلس_انوتات_كوستوم_انوتات_كماب": "pycytominer.cyto_utils.annotate_custom.annotate_cmap",
    "بيسيتومينير_سيتو_وتيلس_انوتات_كوستوم_بريبار_يكستيرنال_ميتاداتا_فور_انوتات": "pycytominer.cyto_utils.annotate_custom.prepare_external_metadata_for_annotate",
    "بيسيتومينير_سيتو_وتيلس_انوتات_كوستوم_كب_كلين": "pycytominer.cyto_utils.annotate_custom.cp_clean",
    "بيسيتومينير_سيتو_وتيلس_بلوكليست_بلوكليست": "pycytominer.cyto_utils.blocklist.Blocklist",
    "بيسيتومينير_سيتو_وتيلس_بلوكليست_بلوكليست_أضف": "pycytominer.cyto_utils.blocklist.Blocklist.add",
    "بيسيتومينير_سيتو_وتيلس_بلوكليست_بلوكليست_إلى_قائمة": "pycytominer.cyto_utils.blocklist.Blocklist.to_list",
    "بيسيتومينير_سيتو_وتيلس_بلوكليست_جلب_بلوكليست_فيتوريس": "pycytominer.cyto_utils.blocklist.get_blocklist_features",
    "بيسيتومينير_سيتو_وتيلس_حمّل_حمّل_بروفيليس": "pycytominer.cyto_utils.load.load_profiles",
    "بيسيتومينير_سيتو_وتيلس_حمّل_حمّل_بلاتيماب": "pycytominer.cyto_utils.load.load_platemap",
    "بيسيتومينير_سيتو_وتيلس_حمّل_حمّل_سيتوتابل_بروفيليس": "pycytominer.cyto_utils.load.load_cytotable_profiles",
    "بيسيتومينير_سيتو_وتيلس_حمّل_حمّل_نبز_فيتوريس": "pycytominer.cyto_utils.load.load_npz_features",
    "بيسيتومينير_سيتو_وتيلس_حمّل_حمّل_نبز_لوكاتيونس": "pycytominer.cyto_utils.load.load_npz_locations",
    "بيسيتومينير_سيتو_وتيلس_حمّل_ريسولف_باركويت_مسار": "pycytominer.cyto_utils.load.resolve_parquet_path",
    "بيسيتومينير_سيتو_وتيلس_حمّل_ريسولف_سيتوتابل_بروفيليس_تارجيت": "pycytominer.cyto_utils.load.resolve_cytotable_profiles_target",
    "بيسيتومينير_سيتو_وتيلس_حمّل_هل_مسار_ا_باركويت_داتاسيت_دير": "pycytominer.cyto_utils.load.is_path_a_parquet_dataset_dir",
    "بيسيتومينير_سيتو_وتيلس_حمّل_هل_مسار_ا_باركويت_ملف": "pycytominer.cyto_utils.load.is_path_a_parquet_file",
    "بيسيتومينير_سيتو_وتيلس_حمّل_ينفير_ديليم": "pycytominer.cyto_utils.load.infer_delim",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_اجريجات_ديب_بروفيلير": "pycytominer.cyto_utils.DeepProfiler_processing.AggregateDeepProfiler",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_اجريجات_ديب_بروفيلير_اجريجات_ديب": "pycytominer.cyto_utils.DeepProfiler_processing.AggregateDeepProfiler.aggregate_deep",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_اجريجات_ديب_بروفيلير_سيتوب_اجريجات": "pycytominer.cyto_utils.DeepProfiler_processing.AggregateDeepProfiler.setup_aggregate",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_ديب_بروفيلير_بيانات": "pycytominer.cyto_utils.DeepProfiler_processing.DeepProfilerData",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_ديب_بروفيلير_بيانات_بويلد_فيلينام_فروم_فهرس": "pycytominer.cyto_utils.DeepProfiler_processing.DeepProfilerData.build_filename_from_index",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_ديب_بروفيلير_بيانات_بويلد_فيليناميس": "pycytominer.cyto_utils.DeepProfiler_processing.DeepProfilerData.build_filenames",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_ديب_بروفيلير_بيانات_يكستراكت_فيلينام_ميتاداتا": "pycytominer.cyto_utils.DeepProfiler_processing.DeepProfilerData.extract_filename_metadata",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_سينجل_سيل_ديب_بروفيلير": "pycytominer.cyto_utils.DeepProfiler_processing.SingleCellDeepProfiler",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_سينجل_سيل_ديب_بروفيلير_جلب_سينجل_سيلس": "pycytominer.cyto_utils.DeepProfiler_processing.SingleCellDeepProfiler.get_single_cells",
    "بيسيتومينير_سيتو_وتيلس_ديب_بروفيلير_بروسيسينج_سينجل_سيل_ديب_بروفيلير_نورماليز_ديب_سينجل_سيلس": "pycytominer.cyto_utils.DeepProfiler_processing.SingleCellDeepProfiler.normalize_deep_single_cells",
    "بيسيتومينير_سيتو_وتيلس_سيل_لوكاتيونس_سيل_لوكاتيون": "pycytominer.cyto_utils.cell_locations.CellLocation",
    "بيسيتومينير_سيتو_وتيلس_سيل_لوكاتيونس_سيل_لوكاتيون_أضف_سيل_لوكاتيون": "pycytominer.cyto_utils.cell_locations.CellLocation.add_cell_location",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس": "pycytominer.cyto_utils.cells.SingleCells",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_اجريجات_بروفيليس": "pycytominer.cyto_utils.cells.SingleCells.aggregate_profiles",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_اجريجات_كومبارتمينت": "pycytominer.cyto_utils.cells.SingleCells.aggregate_compartment",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_جلب_سقل_تابل_كول_ناميس": "pycytominer.cyto_utils.cells.SingleCells.get_sql_table_col_names",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_جلب_سوبسامبل": "pycytominer.cyto_utils.cells.SingleCells.get_subsample",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_حمّل_كومبارتمينت": "pycytominer.cyto_utils.cells.SingleCells.load_compartment",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_حمّل_يماج": "pycytominer.cyto_utils.cells.SingleCells.load_image",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_سوبسامبل_بروفيليس": "pycytominer.cyto_utils.cells.SingleCells.subsample_profiles",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_ضبط_اوتبوت_ملف": "pycytominer.cyto_utils.cells.SingleCells.set_output_file",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_ضبط_سوبسامبل_عشوائي_حالة": "pycytominer.cyto_utils.cells.SingleCells.set_subsample_random_state",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_ضبط_سوبسامبل_فراك": "pycytominer.cyto_utils.cells.SingleCells.set_subsample_frac",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_ضبط_سوبسامبل_ن": "pycytominer.cyto_utils.cells.SingleCells.set_subsample_n",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_عدد_سقل_تابل_روس": "pycytominer.cyto_utils.cells.SingleCells.count_sql_table_rows",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_عدد_سيلس": "pycytominer.cyto_utils.cells.SingleCells.count_cells",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_قسّم_كولومن_كاتيجوريس": "pycytominer.cyto_utils.cells.SingleCells.split_column_categories",
    "بيسيتومينير_سيتو_وتيلس_سيلس_سينجل_سيلس_ميرج_سينجل_سيلس": "pycytominer.cyto_utils.cells.SingleCells.merge_single_cells",
    "بيسيتومينير_سيتو_وتيلس_سينجل_سيل_ينجيست_وتيلس_اسيرت_لينكينج_كولس_كومبليت": "pycytominer.cyto_utils.single_cell_ingest_utils.assert_linking_cols_complete",
    "بيسيتومينير_سيتو_وتيلس_سينجل_سيل_ينجيست_وتيلس_بروفيد_لينكينج_كولس_فيتور_اسم_حدّث": "pycytominer.cyto_utils.single_cell_ingest_utils.provide_linking_cols_feature_name_update",
    "بيسيتومينير_سيتو_وتيلس_سينجل_سيل_ينجيست_وتيلس_جلب_افتراضي_لينكينج_كولس": "pycytominer.cyto_utils.single_cell_ingest_utils.get_default_linking_cols",
    "بيسيتومينير_سيتو_وتيلس_فيتوريس_أسقط_اوتلير_فيتوريس": "pycytominer.cyto_utils.features.drop_outlier_features",
    "بيسيتومينير_سيتو_وتيلس_فيتوريس_عدد_نا_فيتوريس": "pycytominer.cyto_utils.features.count_na_features",
    "بيسيتومينير_سيتو_وتيلس_فيتوريس_كونفيرت_كومبارتمينت_فورمات_إلى_قائمة": "pycytominer.cyto_utils.features.convert_compartment_format_to_list",
    "بيسيتومينير_سيتو_وتيلس_فيتوريس_لابيل_كومبارتمينت": "pycytominer.cyto_utils.features.label_compartment",
    "بيسيتومينير_سيتو_وتيلس_فيتوريس_ينفير_كب_فيتوريس": "pycytominer.cyto_utils.features.infer_cp_features",
    "بيسيتومينير_سيتو_وتيلس_كب_يماج_فيتوريس_اجريجات_فيلدس_عدد": "pycytominer.cyto_utils.cp_image_features.aggregate_fields_count",
    "بيسيتومينير_سيتو_وتيلس_كب_يماج_فيتوريس_اجريجات_يماج_عدد_فيتوريس": "pycytominer.cyto_utils.cp_image_features.aggregate_image_count_features",
    "بيسيتومينير_سيتو_وتيلس_كب_يماج_فيتوريس_اجريجات_يماج_فيتوريس": "pycytominer.cyto_utils.cp_image_features.aggregate_image_features",
    "بيسيتومينير_سيتو_وتيلس_وتيل_اكتب_إلى_ملف_يف_وسير_سبيسيفيس_اوتبوت_ديتيلس": "pycytominer.cyto_utils.util.write_to_file_if_user_specifies_output_details",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_اجريجات_وبيراتيون": "pycytominer.cyto_utils.util.check_aggregate_operation",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_فيلدس_من_عرض": "pycytominer.cyto_utils.util.check_fields_of_view",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_فيلدس_من_عرض_فورمات": "pycytominer.cyto_utils.util.check_fields_of_view_format",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_كوريلاتيون_ميثود": "pycytominer.cyto_utils.util.check_correlation_method",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_كومبارتمينتس": "pycytominer.cyto_utils.util.check_compartments",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_كونسينسوس_وبيراتيون": "pycytominer.cyto_utils.util.check_consensus_operation",
    "بيسيتومينير_سيتو_وتيلس_وتيل_تشيك_يماج_فيتوريس": "pycytominer.cyto_utils.util.check_image_features",
    "بيسيتومينير_سيتو_وتيلس_وتيل_جلب_افتراضي_كومبارتمينتس": "pycytominer.cyto_utils.util.get_default_compartments",
    "بيسيتومينير_سيتو_وتيلس_وتيل_جلب_بيرويس_كوريلاتيون": "pycytominer.cyto_utils.util.get_pairwise_correlation",
    "بيسيتومينير_سيتو_وتيلس_وتيل_حمّل_كنون_ميتاداتا_ديكتيوناري": "pycytominer.cyto_utils.util.load_known_metadata_dictionary",
    "بيسيتومينير_سيتو_وتيلس_وتيل_يكستراكت_يماج_فيتوريس": "pycytominer.cyto_utils.util.extract_image_features",
    "بيسيتومينير_كلي_بيسيتومينير_CLI": "pycytominer.cli.PycytominerCLI",
    "بيسيتومينير_كلي_بيسيتومينير_CLI_اجريجات": "pycytominer.cli.PycytominerCLI.aggregate",
    "بيسيتومينير_كلي_بيسيتومينير_CLI_انوتات": "pycytominer.cli.PycytominerCLI.annotate",
    "بيسيتومينير_كلي_بيسيتومينير_CLI_خطأ": "pycytominer.cli.PycytominerCLIError",
    "بيسيتومينير_كلي_بيسيتومينير_CLI_فيتور_سيليكت": "pycytominer.cli.PycytominerCLI.feature_select",
    "بيسيتومينير_كلي_بيسيتومينير_CLI_كونسينسوس": "pycytominer.cli.PycytominerCLI.consensus",
    "بيسيتومينير_كلي_بيسيتومينير_CLI_نورماليز": "pycytominer.cli.PycytominerCLI.normalize",
    "بيسيتومينير_كلي_مين": "pycytominer.cli.main",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_روبوست_MAD": "pycytominer.operations.transform.RobustMAD",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_روبوست_MAD_ترانسفورم": "pycytominer.operations.transform.RobustMAD.transform",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_روبوست_MAD_ضبط_ترانسفورم_ريكويست": "pycytominer.operations.transform.RobustMAD.set_transform_request",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_روبوست_MAD_فيت": "pycytominer.operations.transform.RobustMAD.fit",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_سفيريز": "pycytominer.operations.transform.Spherize",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_سفيريز_ترانسفورم": "pycytominer.operations.transform.Spherize.transform",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_سفيريز_فيت": "pycytominer.operations.transform.Spherize.fit",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_ينفيرس_نورمال_ترانسفورم": "pycytominer.operations.transform.InverseNormalTransform",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_ينفيرس_نورمال_ترانسفورم_ترانسفورم": "pycytominer.operations.transform.InverseNormalTransform.transform",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_ينفيرس_نورمال_ترانسفورم_ضبط_ترانسفورم_ريكويست": "pycytominer.operations.transform.InverseNormalTransform.set_transform_request",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_ينفيرس_نورمال_ترانسفورم_ضبط_فيت_ريكويست": "pycytominer.operations.transform.InverseNormalTransform.set_fit_request",
    "بيسيتومينير_وبيراتيونس_ترانسفورم_ينفيرس_نورمال_ترانسفورم_فيت": "pycytominer.operations.transform.InverseNormalTransform.fit",
}

PYCYTOMINER_CONSTS = {
    "بيسيتومينير_سيتو_وتيلس_بلوكليست_افتراضي_بلوكليست_NAME": "pycytominer.cyto_utils.blocklist.DEFAULT_BLOCKLIST_NAME",
}

IMPORT_MODULES = ['pycytominer', 'pycytominer.aggregate', 'pycytominer.annotate', 'pycytominer.cli', 'pycytominer.consensus', 'pycytominer.cyto_utils.DeepProfiler_processing', 'pycytominer.cyto_utils.anndata_utils', 'pycytominer.cyto_utils.annotate_custom', 'pycytominer.cyto_utils.blocklist', 'pycytominer.cyto_utils.cell_locations', 'pycytominer.cyto_utils.cells', 'pycytominer.cyto_utils.collate', 'pycytominer.cyto_utils.cp_image_features', 'pycytominer.cyto_utils.features', 'pycytominer.cyto_utils.load', 'pycytominer.cyto_utils.modz', 'pycytominer.cyto_utils.output', 'pycytominer.cyto_utils.single_cell_ingest_utils', 'pycytominer.cyto_utils.util', 'pycytominer.cyto_utils.write_gct', 'pycytominer.feature_select', 'pycytominer.normalize', 'pycytominer.operations.correlation_threshold', 'pycytominer.operations.frequency_threshold', 'pycytominer.operations.get_na_columns', 'pycytominer.operations.noise_removal', 'pycytominer.operations.transform', 'pycytominer.operations.variance_threshold']
IMPORT_CHECK = r"(?<![\w.])(?:pycytominer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCYTOMINER_HELP = [
    "# pycytominer - مكتبة pycytominer للغة APL",
]

_PYCYTOMINER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycytominer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCYTOMINER_CONSTS:
        return PYCYTOMINER_CONSTS[word]
    if word in PYCYTOMINER_FUNCS:
        return PYCYTOMINER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCYTOMINER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCYTOMINER_TOKEN.sub(_pycytominer_replace, text)
