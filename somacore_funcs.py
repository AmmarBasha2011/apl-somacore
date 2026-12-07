"""مولّد تلقائياً — مكتبة somacore لـ APL.

مكتبة somacore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية somacore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOMACORE_FUNCS = {
    "سوماكور_أساس_SOMA_وبجيكت": "somacore.base.SOMAObject",
    "سوماكور_أساس_SOMA_وبجيكت_أغلق": "somacore.base.SOMAObject.close",
    "سوماكور_أساس_SOMA_وبجيكت_افتح": "somacore.base.SOMAObject.open",
    "سوماكور_أساس_SOMA_وبجيكت_يكسيستس": "somacore.base.SOMAObject.exists",
    "سوماكور_أنواع_إلى_نص_صف": "somacore.types.to_string_tuple",
    "سوماكور_أنواع_شريحة": "somacore.types.Slice",
    "سوماكور_أنواع_كونتيكست_أساس": "somacore.types.ContextBase",
    "سوماكور_أنواع_نص_ور_تسلسل_طول": "somacore.types.str_or_seq_length",
    "سوماكور_أنواع_هل_شريحة_من": "somacore.types.is_slice_of",
    "سوماكور_أنواع_هل_نونسترينجي_تسلسل": "somacore.types.is_nonstringy_sequence",
    "سوماكور_بيانات_ND_اري": "somacore.data.NDArray",
    "سوماكور_بيانات_ND_اري_إنشاء": "somacore.data.NDArray.create",
    "سوماكور_بيانات_ND_اري_ريسيز": "somacore.data.NDArray.resize",
    "سوماكور_بيانات_اقرأ_تكرار": "somacore.data.ReadIter",
    "سوماكور_بيانات_اقرأ_تكرار_كونكات": "somacore.data.ReadIter.concat",
    "سوماكور_بيانات_بيانات_فرام": "somacore.data.DataFrame",
    "سوماكور_بيانات_بيانات_فرام_إنشاء": "somacore.data.DataFrame.create",
    "سوماكور_بيانات_بيانات_فرام_اقرأ": "somacore.data.DataFrame.read",
    "سوماكور_بيانات_بيانات_فرام_اكتب": "somacore.data.DataFrame.write",
    "سوماكور_بيانات_بيانات_فرام_تشانج_دومين": "somacore.data.DataFrame.change_domain",
    "سوماكور_بيانات_دينس_ND_اري": "somacore.data.DenseNDArray",
    "سوماكور_بيانات_دينس_ND_اري_اقرأ": "somacore.data.DenseNDArray.read",
    "سوماكور_بيانات_دينس_ND_اري_اكتب": "somacore.data.DenseNDArray.write",
    "سوماكور_بيانات_سبارس_ND_اري": "somacore.data.SparseNDArray",
    "سوماكور_بيانات_سبارس_ND_اري_اقرأ": "somacore.data.SparseNDArray.read",
    "سوماكور_بيانات_سبارس_ND_اري_اكتب": "somacore.data.SparseNDArray.write",
    "سوماكور_بيانات_سبارس_اقرأ": "somacore.data.SparseRead",
    "سوماكور_بيانات_سبارس_اقرأ_تابليس": "somacore.data.SparseRead.tables",
    "سوماكور_بيانات_سبارس_اقرأ_دينس_تينسورس": "somacore.data.SparseRead.dense_tensors",
    "سوماكور_بيانات_سبارس_اقرأ_ريكورد_باتشيس": "somacore.data.SparseRead.record_batches",
    "سوماكور_بيانات_سبارس_اقرأ_كوس": "somacore.data.SparseRead.coos",
    "سوماكور_خيارات_I_من_N": "somacore.options.IOfN",
    "سوماكور_خيارات_اقرأ_بارتيتيونس": "somacore.options.ReadPartitions",
    "سوماكور_خيارات_باتش_حجم": "somacore.options.BatchSize",
    "سوماكور_خيارات_نتيجة_وردير": "somacore.options.ResultOrder",
    "سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام": "somacore.spatial.PointCloudDataFrame",
    "سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_إنشاء": "somacore.spatial.PointCloudDataFrame.create",
    "سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_اقرأ": "somacore.spatial.PointCloudDataFrame.read",
    "سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_اقرأ_سباتيال_ريجيون": "somacore.spatial.PointCloudDataFrame.read_spatial_region",
    "سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_اكتب": "somacore.spatial.PointCloudDataFrame.write",
    "سوماكور_سباتيال_جيوميتري_بيانات_فرام": "somacore.spatial.GeometryDataFrame",
    "سوماكور_سباتيال_جيوميتري_بيانات_فرام_إنشاء": "somacore.spatial.GeometryDataFrame.create",
    "سوماكور_سباتيال_جيوميتري_بيانات_فرام_اقرأ": "somacore.spatial.GeometryDataFrame.read",
    "سوماكور_سباتيال_جيوميتري_بيانات_فرام_اقرأ_سباتيال_ريجيون": "somacore.spatial.GeometryDataFrame.read_spatial_region",
    "سوماكور_سباتيال_جيوميتري_بيانات_فرام_اكتب": "somacore.spatial.GeometryDataFrame.write",
    "سوماكور_سباتيال_سباتيال_اقرأ": "somacore.spatial.SpatialRead",
    "سوماكور_سباتيال_مولتيسكال_يماج": "somacore.spatial.MultiscaleImage",
    "سوماكور_سباتيال_مولتيسكال_يماج_أضف_جديد_ليفيل": "somacore.spatial.MultiscaleImage.add_new_level",
    "سوماكور_سباتيال_مولتيسكال_يماج_إنشاء": "somacore.spatial.MultiscaleImage.create",
    "سوماكور_سباتيال_مولتيسكال_يماج_اقرأ_سباتيال_ريجيون": "somacore.spatial.MultiscaleImage.read_spatial_region",
    "سوماكور_سباتيال_مولتيسكال_يماج_جلب_ترانسفورم_إلى_ليفيل": "somacore.spatial.MultiscaleImage.get_transform_to_level",
    "سوماكور_سباتيال_مولتيسكال_يماج_جلب_ترانسفورم_فروم_ليفيل": "somacore.spatial.MultiscaleImage.get_transform_from_level",
    "سوماكور_سباتيال_مولتيسكال_يماج_ضبط": "somacore.spatial.MultiscaleImage.set",
    "سوماكور_سباتيال_مولتيسكال_يماج_ليفيل_شاب": "somacore.spatial.MultiscaleImage.level_shape",
    "سوماكور_سين_سين": "somacore.scene.Scene",
    "سوماكور_سين_سين_أضف_جديد_بوينت_كلاود_داتافرام": "somacore.scene.Scene.add_new_point_cloud_dataframe",
    "سوماكور_سين_سين_أضف_جديد_جيوميتري_داتافرام": "somacore.scene.Scene.add_new_geometry_dataframe",
    "سوماكور_سين_سين_أضف_جديد_مولتيسكال_يماج": "somacore.scene.Scene.add_new_multiscale_image",
    "سوماكور_سين_سين_إنشاء": "somacore.scene.Scene.create",
    "سوماكور_سين_سين_جلب_ترانسفورم_إلى_بوينت_كلاود_داتافرام": "somacore.scene.Scene.get_transform_to_point_cloud_dataframe",
    "سوماكور_سين_سين_جلب_ترانسفورم_إلى_جيوميتري_داتافرام": "somacore.scene.Scene.get_transform_to_geometry_dataframe",
    "سوماكور_سين_سين_جلب_ترانسفورم_إلى_مولتيسكال_يماج": "somacore.scene.Scene.get_transform_to_multiscale_image",
    "سوماكور_سين_سين_جلب_ترانسفورم_فروم_بوينت_كلاود_داتافرام": "somacore.scene.Scene.get_transform_from_point_cloud_dataframe",
    "سوماكور_سين_سين_جلب_ترانسفورم_فروم_جيوميتري_داتافرام": "somacore.scene.Scene.get_transform_from_geometry_dataframe",
    "سوماكور_سين_سين_جلب_ترانسفورم_فروم_مولتيسكال_يماج": "somacore.scene.Scene.get_transform_from_multiscale_image",
    "سوماكور_سين_سين_ضبط_ترانسفورم_إلى_بوينت_كلاود_داتافرام": "somacore.scene.Scene.set_transform_to_point_cloud_dataframe",
    "سوماكور_سين_سين_ضبط_ترانسفورم_إلى_جيوميتري_داتافرام": "somacore.scene.Scene.set_transform_to_geometry_dataframe",
    "سوماكور_سين_سين_ضبط_ترانسفورم_إلى_مولتيسكال_يماج": "somacore.scene.Scene.set_transform_to_multiscale_image",
    "سوماكور_كورديناتيس_اكسيس": "somacore.coordinates.Axis",
    "سوماكور_كورديناتيس_كوردينات_ترانسفورم": "somacore.coordinates.CoordinateTransform",
    "سوماكور_كورديناتيس_كوردينات_ترانسفورم_ينفيرس_ترانسفورم": "somacore.coordinates.CoordinateTransform.inverse_transform",
    "سوماكور_كورديناتيس_كوردينات_سباك": "somacore.coordinates.CoordinateSpace",
    "سوماكور_كوليكتيون_أساس_كوليكتيون": "somacore.collection.BaseCollection",
    "سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_داتافرام": "somacore.collection.BaseCollection.add_new_dataframe",
    "سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_دينس_نداري": "somacore.collection.BaseCollection.add_new_dense_ndarray",
    "سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_سبارس_نداري": "somacore.collection.BaseCollection.add_new_sparse_ndarray",
    "سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_كوليكتيون": "somacore.collection.BaseCollection.add_new_collection",
    "سوماكور_كوليكتيون_أساس_كوليكتيون_إنشاء": "somacore.collection.BaseCollection.create",
    "سوماكور_كوليكتيون_أساس_كوليكتيون_ضبط": "somacore.collection.BaseCollection.set",
    "سوماكور_كوليكتيون_كوليكتيون": "somacore.collection.Collection",
    "سوماكور_كويري_أنواع_فهرس_ليك": "somacore.query.types.IndexLike",
    "سوماكور_كويري_أنواع_فهرس_ليك_جلب_ينديكسير": "somacore.query.types.IndexLike.get_indexer",
    "سوماكور_كويري_اكسيس_اكسيس_كويري": "somacore.query.axis.AxisQuery",
    "سوماكور_كويري_كويري_اكسيس_كولومن_ناميس": "somacore.query.query.AxisColumnNames",
    "سوماكور_كويري_كويري_اكسيس_ينديكسير": "somacore.query.query.AxisIndexer",
    "سوماكور_كويري_كويري_اكسيس_ينديكسير_حسب_فار": "somacore.query.query.AxisIndexer.by_var",
    "سوماكور_كويري_كويري_اكسيس_ينديكسير_حسب_وبس": "somacore.query.query.AxisIndexer.by_obs",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري": "somacore.query.query.ExperimentAxisQuery",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_X": "somacore.query.query.ExperimentAxisQuery.X",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_أغلق": "somacore.query.query.ExperimentAxisQuery.close",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_إلى_انداتا": "somacore.query.query.ExperimentAxisQuery.to_anndata",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فار": "somacore.query.query.ExperimentAxisQuery.var",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فار_جوينيدس": "somacore.query.query.ExperimentAxisQuery.var_joinids",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فار_سين_يدس": "somacore.query.query.ExperimentAxisQuery.var_scene_ids",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فارب": "somacore.query.query.ExperimentAxisQuery.varp",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فارم": "somacore.query.query.ExperimentAxisQuery.varm",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبس": "somacore.query.query.ExperimentAxisQuery.obs",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبس_جوينيدس": "somacore.query.query.ExperimentAxisQuery.obs_joinids",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبس_سين_يدس": "somacore.query.query.ExperimentAxisQuery.obs_scene_ids",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبسب": "somacore.query.query.ExperimentAxisQuery.obsp",
    "سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبسم": "somacore.query.query.ExperimentAxisQuery.obsm",
    "سوماكور_كويري_كويري_يكسبيريمينتيش": "somacore.query.query.Experimentish",
    "سوماكور_ميسوريمينت_ميسوريمينت": "somacore.measurement.Measurement",
    "سوماكور_يكسبيريمينت_يكسبيريمينت": "somacore.experiment.Experiment",
    "سوماكور_يكسبيريمينت_يكسبيريمينت_اكسيس_كويري": "somacore.experiment.Experiment.axis_query",
}

SOMACORE_CONSTS = {
    "سوماكور_خيارات_SOMA_جوينيد": "somacore.options.SOMA_JOINID",
    "سوماكور_خيارات_SOMA_جيوميتري": "somacore.options.SOMA_GEOMETRY",
}

IMPORT_MODULES = ['somacore', 'somacore.base', 'somacore.collection', 'somacore.coordinates', 'somacore.data', 'somacore.experiment', 'somacore.measurement', 'somacore.options', 'somacore.query.axis', 'somacore.query.query', 'somacore.query.types', 'somacore.scene', 'somacore.spatial', 'somacore.types']
IMPORT_CHECK = r"(?<![\w.])(?:somacore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOMACORE_HELP = [
    "# somacore - مكتبة somacore للغة APL",
]

_SOMACORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _somacore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOMACORE_CONSTS:
        return SOMACORE_CONSTS[word]
    if word in SOMACORE_FUNCS:
        return SOMACORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOMACORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOMACORE_TOKEN.sub(_somacore_replace, text)
