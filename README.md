Last updated: 2026-12-04

# مكتبة albucore للغة APL

مكتبة albucore للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `albucore`.

## التثبيت

```
عمار مكتبة تحميل albucore
```

أو من داخل مشروعك:

```apl
استورد albucore
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `albucore`، فلازم تكون متسطبة:

```
pip install albucore
```

## الكلمات اللي بتضيفها

**108 عنصراً عربياً** (الدوال: 92، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `البوكور_ديكوراتورس_باتش_ترانسفورم` | `albucore.decorators.batch_transform` | دالة |
| `البوكور_ديكوراتورس_بريسيرف_تشانيل_ديم` | `albucore.decorators.preserve_channel_dim` | دالة |
| `البوكور_ديكوراتورس_جلب_شاب_نوع` | `albucore.decorators.get_shape_type` | دالة |
| `البوكور_ديكوراتورس_ريستور_3_د` | `albucore.decorators.restore_3d` | دالة |
| `البوكور_ديكوراتورس_ريستور_3_د_تشانيل` | `albucore.decorators.restore_3d_channel` | دالة |
| `البوكور_ديكوراتورس_ريستور_3_د_كيب_ديبث` | `albucore.decorators.restore_3d_keep_depth` | دالة |
| `البوكور_ديكوراتورس_ريستور_باتش` | `albucore.decorators.restore_batch` | دالة |
| `البوكور_ديكوراتورس_ريستور_باتش_3_د` | `albucore.decorators.restore_batch_3d` | دالة |
| `البوكور_ديكوراتورس_ريستور_باتش_3_د_تشانيل` | `albucore.decorators.restore_batch_3d_channel` | دالة |
| `البوكور_ديكوراتورس_ريستور_باتش_3_د_كيب_ديبث` | `albucore.decorators.restore_batch_3d_keep_depth` | دالة |
| `البوكور_ديكوراتورس_ريستور_باتش_تشانيل` | `albucore.decorators.restore_batch_channel` | دالة |
| `البوكور_ديكوراتورس_ريستور_فروم_تشانيل` | `albucore.decorators.restore_from_channel` | دالة |
| `البوكور_ديكوراتورس_ريستور_فروم_سباتيال` | `albucore.decorators.restore_from_spatial` | دالة |
| `البوكور_ديكوراتورس_ريشاب_3_د` | `albucore.decorators.reshape_3d` | دالة |
| `البوكور_ديكوراتورس_ريشاب_3_د_تشانيل` | `albucore.decorators.reshape_3d_channel` | دالة |
| `البوكور_ديكوراتورس_ريشاب_3_د_كيب_ديبث` | `albucore.decorators.reshape_3d_keep_depth` | دالة |
| `البوكور_ديكوراتورس_ريشاب_باتش` | `albucore.decorators.reshape_batch` | دالة |
| `البوكور_ديكوراتورس_ريشاب_باتش_3_د` | `albucore.decorators.reshape_batch_3d` | دالة |
| `البوكور_ديكوراتورس_ريشاب_باتش_3_د_تشانيل` | `albucore.decorators.reshape_batch_3d_channel` | دالة |
| `البوكور_ديكوراتورس_ريشاب_باتش_3_د_كيب_ديبث` | `albucore.decorators.reshape_batch_3d_keep_depth` | دالة |
| `البوكور_ديكوراتورس_ريشاب_باتش_تشانيل` | `albucore.decorators.reshape_batch_channel` | دالة |
| `البوكور_ديكوراتورس_ريشاب_فور_تشانيل` | `albucore.decorators.reshape_for_channel` | دالة |
| `البوكور_ديكوراتورس_ريشاب_فور_سباتيال` | `albucore.decorators.reshape_for_spatial` | دالة |
| `البوكور_ديكوراتورس_كونتيجواوس` | `albucore.decorators.contiguous` | دالة |
| `البوكور_فونكتيونس_أضف` | `albucore.functions.add` | دالة |
| `البوكور_فونكتيونس_أضف_اري` | `albucore.functions.add_array` | دالة |
| `البوكور_فونكتيونس_أضف_اري_سيمسيمد` | `albucore.functions.add_array_simsimd` | دالة |
| `البوكور_فونكتيونس_أضف_فيكتور` | `albucore.functions.add_vector` | دالة |
| `البوكور_فونكتيونس_أضف_كونستانت` | `albucore.functions.add_constant` | دالة |
| `البوكور_فونكتيونس_أضف_كونستانت_سيمسيمد` | `albucore.functions.add_constant_simsimd` | دالة |
| `البوكور_فونكتيونس_أضف_لوت` | `albucore.functions.add_lut` | دالة |
| `البوكور_فونكتيونس_أضف_نومبي` | `albucore.functions.add_numpy` | دالة |
| `البوكور_فونكتيونس_أضف_وبينكف` | `albucore.functions.add_opencv` | دالة |
| `البوكور_فونكتيونس_أضف_ويغتيد` | `albucore.functions.add_weighted` | دالة |
| `البوكور_فونكتيونس_أضف_ويغتيد_سيمسيمد` | `albucore.functions.add_weighted_simsimd` | دالة |
| `البوكور_فونكتيونس_أضف_ويغتيد_لوت` | `albucore.functions.add_weighted_lut` | دالة |
| `البوكور_فونكتيونس_أضف_ويغتيد_نومبي` | `albucore.functions.add_weighted_numpy` | دالة |
| `البوكور_فونكتيونس_أضف_ويغتيد_وبينكف` | `albucore.functions.add_weighted_opencv` | دالة |
| `البوكور_فونكتيونس_إلى_عشري` | `albucore.functions.to_float` | دالة |
| `البوكور_فونكتيونس_إلى_عشري_لوت` | `albucore.functions.to_float_lut` | دالة |
| `البوكور_فونكتيونس_إلى_عشري_نومبي` | `albucore.functions.to_float_numpy` | دالة |
| `البوكور_فونكتيونس_إلى_عشري_وبينكف` | `albucore.functions.to_float_opencv` | دالة |
| `البوكور_فونكتيونس_إنشاء_لوت_اري` | `albucore.functions.create_lut_array` | دالة |
| `البوكور_فونكتيونس_ابلي_لوت` | `albucore.functions.apply_lut` | دالة |
| `البوكور_فونكتيونس_ابلي_نومبي` | `albucore.functions.apply_numpy` | دالة |
| `البوكور_فونكتيونس_بريبار_قيمة_وبينكف` | `albucore.functions.prepare_value_opencv` | دالة |
| `البوكور_فونكتيونس_بوير` | `albucore.functions.power` | دالة |
| `البوكور_فونكتيونس_بوير_لوت` | `albucore.functions.power_lut` | دالة |
| `البوكور_فونكتيونس_بوير_نومبي` | `albucore.functions.power_numpy` | دالة |
| `البوكور_فونكتيونس_بوير_وبينكف` | `albucore.functions.power_opencv` | دالة |
| `البوكور_فونكتيونس_سز_لوت` | `albucore.functions.sz_lut` | دالة |
| `البوكور_فونكتيونس_عشري_32_يو` | `albucore.functions.float32_io` | دالة |
| `البوكور_فونكتيونس_فروم_عشري` | `albucore.functions.from_float` | دالة |
| `البوكور_فونكتيونس_فروم_عشري_نومبي` | `albucore.functions.from_float_numpy` | دالة |
| `البوكور_فونكتيونس_فروم_عشري_وبينكف` | `albucore.functions.from_float_opencv` | دالة |
| `البوكور_فونكتيونس_فليب` | `albucore.functions.vflip` | دالة |
| `البوكور_فونكتيونس_فليب_كف_2` | `albucore.functions.vflip_cv2` | دالة |
| `البوكور_فونكتيونس_فليب_نومبي` | `albucore.functions.vflip_numpy` | دالة |
| `البوكور_فونكتيونس_مولتيبلي` | `albucore.functions.multiply` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_أضف` | `albucore.functions.multiply_add` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_أضف_لوت` | `albucore.functions.multiply_add_lut` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_أضف_نومبي` | `albucore.functions.multiply_add_numpy` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_أضف_وبينكف` | `albucore.functions.multiply_add_opencv` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_حسب_اري` | `albucore.functions.multiply_by_array` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_حسب_فيكتور` | `albucore.functions.multiply_by_vector` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_حسب_كونستانت` | `albucore.functions.multiply_by_constant` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_حسب_كونستانت_سيمسيمد` | `albucore.functions.multiply_by_constant_simsimd` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_لوت` | `albucore.functions.multiply_lut` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_نومبي` | `albucore.functions.multiply_numpy` | دالة |
| `البوكور_فونكتيونس_مولتيبلي_وبينكف` | `albucore.functions.multiply_opencv` | دالة |
| `البوكور_فونكتيونس_نورماليز` | `albucore.functions.normalize` | دالة |
| `البوكور_فونكتيونس_نورماليز_بير_يماج` | `albucore.functions.normalize_per_image` | دالة |
| `البوكور_فونكتيونس_نورماليز_بير_يماج_لوت` | `albucore.functions.normalize_per_image_lut` | دالة |
| `البوكور_فونكتيونس_نورماليز_بير_يماج_نومبي` | `albucore.functions.normalize_per_image_numpy` | دالة |
| `البوكور_فونكتيونس_نورماليز_بير_يماج_وبينكف` | `albucore.functions.normalize_per_image_opencv` | دالة |
| `البوكور_فونكتيونس_نورماليز_لوت` | `albucore.functions.normalize_lut` | دالة |
| `البوكور_فونكتيونس_نورماليز_نومبي` | `albucore.functions.normalize_numpy` | دالة |
| `البوكور_فونكتيونس_نورماليز_وبينكف` | `albucore.functions.normalize_opencv` | دالة |
| `البوكور_فونكتيونس_هفليب` | `albucore.functions.hflip` | دالة |
| `البوكور_فونكتيونس_هفليب_كف_2` | `albucore.functions.hflip_cv2` | دالة |
| `البوكور_فونكتيونس_هفليب_نومبي` | `albucore.functions.hflip_numpy` | دالة |
| `البوكور_فونكتيونس_وينت_8_يو` | `albucore.functions.uint8_io` | دالة |
| `البوكور_وتيلس_جلب_أقصى_قيمة` | `albucore.utils.get_max_value` | دالة |
| `البوكور_وتيلس_جلب_نوم_تشانيلس` | `albucore.utils.get_num_channels` | دالة |
| `البوكور_وتيلس_جلب_وبينكف_دتيب_فروم_نومبي` | `albucore.utils.get_opencv_dtype_from_numpy` | دالة |
| `البوكور_وتيلس_كليب` | `albucore.utils.clip` | دالة |
| `البوكور_وتيلس_كليبيد` | `albucore.utils.clipped` | دالة |
| `البوكور_وتيلس_كونفيرت_قيمة` | `albucore.utils.convert_value` | دالة |
| `البوكور_وتيلس_ميب_بروسيس_ين_تشونكس` | `albucore.utils.maybe_process_in_chunks` | دالة |
| `البوكور_وتيلس_هل_جريسكال_يماج` | `albucore.utils.is_grayscale_image` | دالة |
| `البوكور_وتيلس_هل_رجب_يماج` | `albucore.utils.is_rgb_image` | دالة |
| `البوكور_وتيلس_هل_مولتيسبيكترال_يماج` | `albucore.utils.is_multispectral_image` | دالة |
| `البوكور_FOUR` | `albucore.FOUR` | ثابت |
| `البوكور_MAX_وبينكف_وركينج_تشانيلس` | `albucore.MAX_OPENCV_WORKING_CHANNELS` | ثابت |
| `البوكور_MONO_تشانيل_ديمينسيونس` | `albucore.MONO_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_NUM_MULTI_تشانيل_ديمينسيونس` | `albucore.NUM_MULTI_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_NUM_RGB_تشانيلس` | `albucore.NUM_RGB_CHANNELS` | ثابت |
| `البوكور_TWO` | `albucore.TWO` | ثابت |
| `البوكور_ديكوراتورس_MONO_تشانيل_ديمينسيونس` | `albucore.decorators.MONO_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_ديكوراتورس_NUM_MULTI_تشانيل_ديمينسيونس` | `albucore.decorators.NUM_MULTI_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_فونكتيونس_MAX_وبينكف_وركينج_تشانيلس` | `albucore.functions.MAX_OPENCV_WORKING_CHANNELS` | ثابت |
| `البوكور_فونكتيونس_MONO_تشانيل_ديمينسيونس` | `albucore.functions.MONO_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_وتيلس_FOUR` | `albucore.utils.FOUR` | ثابت |
| `البوكور_وتيلس_MAX_وبينكف_وركينج_تشانيلس` | `albucore.utils.MAX_OPENCV_WORKING_CHANNELS` | ثابت |
| `البوكور_وتيلس_MONO_تشانيل_ديمينسيونس` | `albucore.utils.MONO_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_وتيلس_NUM_MULTI_تشانيل_ديمينسيونس` | `albucore.utils.NUM_MULTI_CHANNEL_DIMENSIONS` | ثابت |
| `البوكور_وتيلس_NUM_RGB_تشانيلس` | `albucore.utils.NUM_RGB_CHANNELS` | ثابت |
| `البوكور_وتيلس_TWO` | `albucore.utils.TWO` | ثابت |
