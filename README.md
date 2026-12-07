# مكتبة somacore للغة APL

مكتبة somacore للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `somacore`.

## التثبيت

```
عمار مكتبة تحميل somacore
```

أو من داخل مشروعك:

```apl
استورد somacore
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `somacore`، فلازم تكون متسطبة:

```
pip install somacore
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 105، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوماكور_أساس_SOMA_وبجيكت` | `somacore.base.SOMAObject` | دالة |
| `سوماكور_أساس_SOMA_وبجيكت_أغلق` | `somacore.base.SOMAObject.close` | دالة |
| `سوماكور_أساس_SOMA_وبجيكت_افتح` | `somacore.base.SOMAObject.open` | دالة |
| `سوماكور_أساس_SOMA_وبجيكت_يكسيستس` | `somacore.base.SOMAObject.exists` | دالة |
| `سوماكور_أنواع_إلى_نص_صف` | `somacore.types.to_string_tuple` | دالة |
| `سوماكور_أنواع_شريحة` | `somacore.types.Slice` | دالة |
| `سوماكور_أنواع_كونتيكست_أساس` | `somacore.types.ContextBase` | دالة |
| `سوماكور_أنواع_نص_ور_تسلسل_طول` | `somacore.types.str_or_seq_length` | دالة |
| `سوماكور_أنواع_هل_شريحة_من` | `somacore.types.is_slice_of` | دالة |
| `سوماكور_أنواع_هل_نونسترينجي_تسلسل` | `somacore.types.is_nonstringy_sequence` | دالة |
| `سوماكور_بيانات_ND_اري` | `somacore.data.NDArray` | دالة |
| `سوماكور_بيانات_ND_اري_إنشاء` | `somacore.data.NDArray.create` | دالة |
| `سوماكور_بيانات_ND_اري_ريسيز` | `somacore.data.NDArray.resize` | دالة |
| `سوماكور_بيانات_اقرأ_تكرار` | `somacore.data.ReadIter` | دالة |
| `سوماكور_بيانات_اقرأ_تكرار_كونكات` | `somacore.data.ReadIter.concat` | دالة |
| `سوماكور_بيانات_بيانات_فرام` | `somacore.data.DataFrame` | دالة |
| `سوماكور_بيانات_بيانات_فرام_إنشاء` | `somacore.data.DataFrame.create` | دالة |
| `سوماكور_بيانات_بيانات_فرام_اقرأ` | `somacore.data.DataFrame.read` | دالة |
| `سوماكور_بيانات_بيانات_فرام_اكتب` | `somacore.data.DataFrame.write` | دالة |
| `سوماكور_بيانات_بيانات_فرام_تشانج_دومين` | `somacore.data.DataFrame.change_domain` | دالة |
| `سوماكور_بيانات_دينس_ND_اري` | `somacore.data.DenseNDArray` | دالة |
| `سوماكور_بيانات_دينس_ND_اري_اقرأ` | `somacore.data.DenseNDArray.read` | دالة |
| `سوماكور_بيانات_دينس_ND_اري_اكتب` | `somacore.data.DenseNDArray.write` | دالة |
| `سوماكور_بيانات_سبارس_ND_اري` | `somacore.data.SparseNDArray` | دالة |
| `سوماكور_بيانات_سبارس_ND_اري_اقرأ` | `somacore.data.SparseNDArray.read` | دالة |
| `سوماكور_بيانات_سبارس_ND_اري_اكتب` | `somacore.data.SparseNDArray.write` | دالة |
| `سوماكور_بيانات_سبارس_اقرأ` | `somacore.data.SparseRead` | دالة |
| `سوماكور_بيانات_سبارس_اقرأ_تابليس` | `somacore.data.SparseRead.tables` | دالة |
| `سوماكور_بيانات_سبارس_اقرأ_دينس_تينسورس` | `somacore.data.SparseRead.dense_tensors` | دالة |
| `سوماكور_بيانات_سبارس_اقرأ_ريكورد_باتشيس` | `somacore.data.SparseRead.record_batches` | دالة |
| `سوماكور_بيانات_سبارس_اقرأ_كوس` | `somacore.data.SparseRead.coos` | دالة |
| `سوماكور_خيارات_I_من_N` | `somacore.options.IOfN` | دالة |
| `سوماكور_خيارات_اقرأ_بارتيتيونس` | `somacore.options.ReadPartitions` | دالة |
| `سوماكور_خيارات_باتش_حجم` | `somacore.options.BatchSize` | دالة |
| `سوماكور_خيارات_نتيجة_وردير` | `somacore.options.ResultOrder` | دالة |
| `سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام` | `somacore.spatial.PointCloudDataFrame` | دالة |
| `سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_إنشاء` | `somacore.spatial.PointCloudDataFrame.create` | دالة |
| `سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_اقرأ` | `somacore.spatial.PointCloudDataFrame.read` | دالة |
| `سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_اقرأ_سباتيال_ريجيون` | `somacore.spatial.PointCloudDataFrame.read_spatial_region` | دالة |
| `سوماكور_سباتيال_بوينت_كلاود_بيانات_فرام_اكتب` | `somacore.spatial.PointCloudDataFrame.write` | دالة |
| `سوماكور_سباتيال_جيوميتري_بيانات_فرام` | `somacore.spatial.GeometryDataFrame` | دالة |
| `سوماكور_سباتيال_جيوميتري_بيانات_فرام_إنشاء` | `somacore.spatial.GeometryDataFrame.create` | دالة |
| `سوماكور_سباتيال_جيوميتري_بيانات_فرام_اقرأ` | `somacore.spatial.GeometryDataFrame.read` | دالة |
| `سوماكور_سباتيال_جيوميتري_بيانات_فرام_اقرأ_سباتيال_ريجيون` | `somacore.spatial.GeometryDataFrame.read_spatial_region` | دالة |
| `سوماكور_سباتيال_جيوميتري_بيانات_فرام_اكتب` | `somacore.spatial.GeometryDataFrame.write` | دالة |
| `سوماكور_سباتيال_سباتيال_اقرأ` | `somacore.spatial.SpatialRead` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج` | `somacore.spatial.MultiscaleImage` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_أضف_جديد_ليفيل` | `somacore.spatial.MultiscaleImage.add_new_level` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_إنشاء` | `somacore.spatial.MultiscaleImage.create` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_اقرأ_سباتيال_ريجيون` | `somacore.spatial.MultiscaleImage.read_spatial_region` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_جلب_ترانسفورم_إلى_ليفيل` | `somacore.spatial.MultiscaleImage.get_transform_to_level` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_جلب_ترانسفورم_فروم_ليفيل` | `somacore.spatial.MultiscaleImage.get_transform_from_level` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_ضبط` | `somacore.spatial.MultiscaleImage.set` | دالة |
| `سوماكور_سباتيال_مولتيسكال_يماج_ليفيل_شاب` | `somacore.spatial.MultiscaleImage.level_shape` | دالة |
| `سوماكور_سين_سين` | `somacore.scene.Scene` | دالة |
| `سوماكور_سين_سين_أضف_جديد_بوينت_كلاود_داتافرام` | `somacore.scene.Scene.add_new_point_cloud_dataframe` | دالة |
| `سوماكور_سين_سين_أضف_جديد_جيوميتري_داتافرام` | `somacore.scene.Scene.add_new_geometry_dataframe` | دالة |
| `سوماكور_سين_سين_أضف_جديد_مولتيسكال_يماج` | `somacore.scene.Scene.add_new_multiscale_image` | دالة |
| `سوماكور_سين_سين_إنشاء` | `somacore.scene.Scene.create` | دالة |
| `سوماكور_سين_سين_جلب_ترانسفورم_إلى_بوينت_كلاود_داتافرام` | `somacore.scene.Scene.get_transform_to_point_cloud_dataframe` | دالة |
| `سوماكور_سين_سين_جلب_ترانسفورم_إلى_جيوميتري_داتافرام` | `somacore.scene.Scene.get_transform_to_geometry_dataframe` | دالة |
| `سوماكور_سين_سين_جلب_ترانسفورم_إلى_مولتيسكال_يماج` | `somacore.scene.Scene.get_transform_to_multiscale_image` | دالة |
| `سوماكور_سين_سين_جلب_ترانسفورم_فروم_بوينت_كلاود_داتافرام` | `somacore.scene.Scene.get_transform_from_point_cloud_dataframe` | دالة |
| `سوماكور_سين_سين_جلب_ترانسفورم_فروم_جيوميتري_داتافرام` | `somacore.scene.Scene.get_transform_from_geometry_dataframe` | دالة |
| `سوماكور_سين_سين_جلب_ترانسفورم_فروم_مولتيسكال_يماج` | `somacore.scene.Scene.get_transform_from_multiscale_image` | دالة |
| `سوماكور_سين_سين_ضبط_ترانسفورم_إلى_بوينت_كلاود_داتافرام` | `somacore.scene.Scene.set_transform_to_point_cloud_dataframe` | دالة |
| `سوماكور_سين_سين_ضبط_ترانسفورم_إلى_جيوميتري_داتافرام` | `somacore.scene.Scene.set_transform_to_geometry_dataframe` | دالة |
| `سوماكور_سين_سين_ضبط_ترانسفورم_إلى_مولتيسكال_يماج` | `somacore.scene.Scene.set_transform_to_multiscale_image` | دالة |
| `سوماكور_كورديناتيس_اكسيس` | `somacore.coordinates.Axis` | دالة |
| `سوماكور_كورديناتيس_كوردينات_ترانسفورم` | `somacore.coordinates.CoordinateTransform` | دالة |
| `سوماكور_كورديناتيس_كوردينات_ترانسفورم_ينفيرس_ترانسفورم` | `somacore.coordinates.CoordinateTransform.inverse_transform` | دالة |
| `سوماكور_كورديناتيس_كوردينات_سباك` | `somacore.coordinates.CoordinateSpace` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون` | `somacore.collection.BaseCollection` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_داتافرام` | `somacore.collection.BaseCollection.add_new_dataframe` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_دينس_نداري` | `somacore.collection.BaseCollection.add_new_dense_ndarray` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_سبارس_نداري` | `somacore.collection.BaseCollection.add_new_sparse_ndarray` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون_أضف_جديد_كوليكتيون` | `somacore.collection.BaseCollection.add_new_collection` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون_إنشاء` | `somacore.collection.BaseCollection.create` | دالة |
| `سوماكور_كوليكتيون_أساس_كوليكتيون_ضبط` | `somacore.collection.BaseCollection.set` | دالة |
| `سوماكور_كوليكتيون_كوليكتيون` | `somacore.collection.Collection` | دالة |
| `سوماكور_كويري_أنواع_فهرس_ليك` | `somacore.query.types.IndexLike` | دالة |
| `سوماكور_كويري_أنواع_فهرس_ليك_جلب_ينديكسير` | `somacore.query.types.IndexLike.get_indexer` | دالة |
| `سوماكور_كويري_اكسيس_اكسيس_كويري` | `somacore.query.axis.AxisQuery` | دالة |
| `سوماكور_كويري_كويري_اكسيس_كولومن_ناميس` | `somacore.query.query.AxisColumnNames` | دالة |
| `سوماكور_كويري_كويري_اكسيس_ينديكسير` | `somacore.query.query.AxisIndexer` | دالة |
| `سوماكور_كويري_كويري_اكسيس_ينديكسير_حسب_فار` | `somacore.query.query.AxisIndexer.by_var` | دالة |
| `سوماكور_كويري_كويري_اكسيس_ينديكسير_حسب_وبس` | `somacore.query.query.AxisIndexer.by_obs` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري` | `somacore.query.query.ExperimentAxisQuery` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_X` | `somacore.query.query.ExperimentAxisQuery.X` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_أغلق` | `somacore.query.query.ExperimentAxisQuery.close` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_إلى_انداتا` | `somacore.query.query.ExperimentAxisQuery.to_anndata` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فار` | `somacore.query.query.ExperimentAxisQuery.var` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فار_جوينيدس` | `somacore.query.query.ExperimentAxisQuery.var_joinids` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فار_سين_يدس` | `somacore.query.query.ExperimentAxisQuery.var_scene_ids` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فارب` | `somacore.query.query.ExperimentAxisQuery.varp` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_فارم` | `somacore.query.query.ExperimentAxisQuery.varm` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبس` | `somacore.query.query.ExperimentAxisQuery.obs` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبس_جوينيدس` | `somacore.query.query.ExperimentAxisQuery.obs_joinids` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبس_سين_يدس` | `somacore.query.query.ExperimentAxisQuery.obs_scene_ids` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبسب` | `somacore.query.query.ExperimentAxisQuery.obsp` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينت_اكسيس_كويري_وبسم` | `somacore.query.query.ExperimentAxisQuery.obsm` | دالة |
| `سوماكور_كويري_كويري_يكسبيريمينتيش` | `somacore.query.query.Experimentish` | دالة |
| `سوماكور_ميسوريمينت_ميسوريمينت` | `somacore.measurement.Measurement` | دالة |
| `سوماكور_يكسبيريمينت_يكسبيريمينت` | `somacore.experiment.Experiment` | دالة |
| `سوماكور_يكسبيريمينت_يكسبيريمينت_اكسيس_كويري` | `somacore.experiment.Experiment.axis_query` | دالة |
| `سوماكور_خيارات_SOMA_جوينيد` | `somacore.options.SOMA_JOINID` | ثابت |
| `سوماكور_خيارات_SOMA_جيوميتري` | `somacore.options.SOMA_GEOMETRY` | ثابت |
