"""مولّد تلقائياً — مكتبة albucore لـ APL.

مكتبة albucore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية albucore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALBUCORE_FUNCS = {
    "البوكور_ديكوراتورس_باتش_ترانسفورم": "albucore.decorators.batch_transform",
    "البوكور_ديكوراتورس_بريسيرف_تشانيل_ديم": "albucore.decorators.preserve_channel_dim",
    "البوكور_ديكوراتورس_جلب_شاب_نوع": "albucore.decorators.get_shape_type",
    "البوكور_ديكوراتورس_ريستور_3_د": "albucore.decorators.restore_3d",
    "البوكور_ديكوراتورس_ريستور_3_د_تشانيل": "albucore.decorators.restore_3d_channel",
    "البوكور_ديكوراتورس_ريستور_3_د_كيب_ديبث": "albucore.decorators.restore_3d_keep_depth",
    "البوكور_ديكوراتورس_ريستور_باتش": "albucore.decorators.restore_batch",
    "البوكور_ديكوراتورس_ريستور_باتش_3_د": "albucore.decorators.restore_batch_3d",
    "البوكور_ديكوراتورس_ريستور_باتش_3_د_تشانيل": "albucore.decorators.restore_batch_3d_channel",
    "البوكور_ديكوراتورس_ريستور_باتش_3_د_كيب_ديبث": "albucore.decorators.restore_batch_3d_keep_depth",
    "البوكور_ديكوراتورس_ريستور_باتش_تشانيل": "albucore.decorators.restore_batch_channel",
    "البوكور_ديكوراتورس_ريستور_فروم_تشانيل": "albucore.decorators.restore_from_channel",
    "البوكور_ديكوراتورس_ريستور_فروم_سباتيال": "albucore.decorators.restore_from_spatial",
    "البوكور_ديكوراتورس_ريشاب_3_د": "albucore.decorators.reshape_3d",
    "البوكور_ديكوراتورس_ريشاب_3_د_تشانيل": "albucore.decorators.reshape_3d_channel",
    "البوكور_ديكوراتورس_ريشاب_3_د_كيب_ديبث": "albucore.decorators.reshape_3d_keep_depth",
    "البوكور_ديكوراتورس_ريشاب_باتش": "albucore.decorators.reshape_batch",
    "البوكور_ديكوراتورس_ريشاب_باتش_3_د": "albucore.decorators.reshape_batch_3d",
    "البوكور_ديكوراتورس_ريشاب_باتش_3_د_تشانيل": "albucore.decorators.reshape_batch_3d_channel",
    "البوكور_ديكوراتورس_ريشاب_باتش_3_د_كيب_ديبث": "albucore.decorators.reshape_batch_3d_keep_depth",
    "البوكور_ديكوراتورس_ريشاب_باتش_تشانيل": "albucore.decorators.reshape_batch_channel",
    "البوكور_ديكوراتورس_ريشاب_فور_تشانيل": "albucore.decorators.reshape_for_channel",
    "البوكور_ديكوراتورس_ريشاب_فور_سباتيال": "albucore.decorators.reshape_for_spatial",
    "البوكور_ديكوراتورس_كونتيجواوس": "albucore.decorators.contiguous",
    "البوكور_فونكتيونس_أضف": "albucore.functions.add",
    "البوكور_فونكتيونس_أضف_اري": "albucore.functions.add_array",
    "البوكور_فونكتيونس_أضف_اري_سيمسيمد": "albucore.functions.add_array_simsimd",
    "البوكور_فونكتيونس_أضف_فيكتور": "albucore.functions.add_vector",
    "البوكور_فونكتيونس_أضف_كونستانت": "albucore.functions.add_constant",
    "البوكور_فونكتيونس_أضف_كونستانت_سيمسيمد": "albucore.functions.add_constant_simsimd",
    "البوكور_فونكتيونس_أضف_لوت": "albucore.functions.add_lut",
    "البوكور_فونكتيونس_أضف_نومبي": "albucore.functions.add_numpy",
    "البوكور_فونكتيونس_أضف_وبينكف": "albucore.functions.add_opencv",
    "البوكور_فونكتيونس_أضف_ويغتيد": "albucore.functions.add_weighted",
    "البوكور_فونكتيونس_أضف_ويغتيد_سيمسيمد": "albucore.functions.add_weighted_simsimd",
    "البوكور_فونكتيونس_أضف_ويغتيد_لوت": "albucore.functions.add_weighted_lut",
    "البوكور_فونكتيونس_أضف_ويغتيد_نومبي": "albucore.functions.add_weighted_numpy",
    "البوكور_فونكتيونس_أضف_ويغتيد_وبينكف": "albucore.functions.add_weighted_opencv",
    "البوكور_فونكتيونس_إلى_عشري": "albucore.functions.to_float",
    "البوكور_فونكتيونس_إلى_عشري_لوت": "albucore.functions.to_float_lut",
    "البوكور_فونكتيونس_إلى_عشري_نومبي": "albucore.functions.to_float_numpy",
    "البوكور_فونكتيونس_إلى_عشري_وبينكف": "albucore.functions.to_float_opencv",
    "البوكور_فونكتيونس_إنشاء_لوت_اري": "albucore.functions.create_lut_array",
    "البوكور_فونكتيونس_ابلي_لوت": "albucore.functions.apply_lut",
    "البوكور_فونكتيونس_ابلي_نومبي": "albucore.functions.apply_numpy",
    "البوكور_فونكتيونس_بريبار_قيمة_وبينكف": "albucore.functions.prepare_value_opencv",
    "البوكور_فونكتيونس_بوير": "albucore.functions.power",
    "البوكور_فونكتيونس_بوير_لوت": "albucore.functions.power_lut",
    "البوكور_فونكتيونس_بوير_نومبي": "albucore.functions.power_numpy",
    "البوكور_فونكتيونس_بوير_وبينكف": "albucore.functions.power_opencv",
    "البوكور_فونكتيونس_سز_لوت": "albucore.functions.sz_lut",
    "البوكور_فونكتيونس_عشري_32_يو": "albucore.functions.float32_io",
    "البوكور_فونكتيونس_فروم_عشري": "albucore.functions.from_float",
    "البوكور_فونكتيونس_فروم_عشري_نومبي": "albucore.functions.from_float_numpy",
    "البوكور_فونكتيونس_فروم_عشري_وبينكف": "albucore.functions.from_float_opencv",
    "البوكور_فونكتيونس_فليب": "albucore.functions.vflip",
    "البوكور_فونكتيونس_فليب_كف_2": "albucore.functions.vflip_cv2",
    "البوكور_فونكتيونس_فليب_نومبي": "albucore.functions.vflip_numpy",
    "البوكور_فونكتيونس_مولتيبلي": "albucore.functions.multiply",
    "البوكور_فونكتيونس_مولتيبلي_أضف": "albucore.functions.multiply_add",
    "البوكور_فونكتيونس_مولتيبلي_أضف_لوت": "albucore.functions.multiply_add_lut",
    "البوكور_فونكتيونس_مولتيبلي_أضف_نومبي": "albucore.functions.multiply_add_numpy",
    "البوكور_فونكتيونس_مولتيبلي_أضف_وبينكف": "albucore.functions.multiply_add_opencv",
    "البوكور_فونكتيونس_مولتيبلي_حسب_اري": "albucore.functions.multiply_by_array",
    "البوكور_فونكتيونس_مولتيبلي_حسب_فيكتور": "albucore.functions.multiply_by_vector",
    "البوكور_فونكتيونس_مولتيبلي_حسب_كونستانت": "albucore.functions.multiply_by_constant",
    "البوكور_فونكتيونس_مولتيبلي_حسب_كونستانت_سيمسيمد": "albucore.functions.multiply_by_constant_simsimd",
    "البوكور_فونكتيونس_مولتيبلي_لوت": "albucore.functions.multiply_lut",
    "البوكور_فونكتيونس_مولتيبلي_نومبي": "albucore.functions.multiply_numpy",
    "البوكور_فونكتيونس_مولتيبلي_وبينكف": "albucore.functions.multiply_opencv",
    "البوكور_فونكتيونس_نورماليز": "albucore.functions.normalize",
    "البوكور_فونكتيونس_نورماليز_بير_يماج": "albucore.functions.normalize_per_image",
    "البوكور_فونكتيونس_نورماليز_بير_يماج_لوت": "albucore.functions.normalize_per_image_lut",
    "البوكور_فونكتيونس_نورماليز_بير_يماج_نومبي": "albucore.functions.normalize_per_image_numpy",
    "البوكور_فونكتيونس_نورماليز_بير_يماج_وبينكف": "albucore.functions.normalize_per_image_opencv",
    "البوكور_فونكتيونس_نورماليز_لوت": "albucore.functions.normalize_lut",
    "البوكور_فونكتيونس_نورماليز_نومبي": "albucore.functions.normalize_numpy",
    "البوكور_فونكتيونس_نورماليز_وبينكف": "albucore.functions.normalize_opencv",
    "البوكور_فونكتيونس_هفليب": "albucore.functions.hflip",
    "البوكور_فونكتيونس_هفليب_كف_2": "albucore.functions.hflip_cv2",
    "البوكور_فونكتيونس_هفليب_نومبي": "albucore.functions.hflip_numpy",
    "البوكور_فونكتيونس_وينت_8_يو": "albucore.functions.uint8_io",
    "البوكور_وتيلس_جلب_أقصى_قيمة": "albucore.utils.get_max_value",
    "البوكور_وتيلس_جلب_نوم_تشانيلس": "albucore.utils.get_num_channels",
    "البوكور_وتيلس_جلب_وبينكف_دتيب_فروم_نومبي": "albucore.utils.get_opencv_dtype_from_numpy",
    "البوكور_وتيلس_كليب": "albucore.utils.clip",
    "البوكور_وتيلس_كليبيد": "albucore.utils.clipped",
    "البوكور_وتيلس_كونفيرت_قيمة": "albucore.utils.convert_value",
    "البوكور_وتيلس_ميب_بروسيس_ين_تشونكس": "albucore.utils.maybe_process_in_chunks",
    "البوكور_وتيلس_هل_جريسكال_يماج": "albucore.utils.is_grayscale_image",
    "البوكور_وتيلس_هل_رجب_يماج": "albucore.utils.is_rgb_image",
    "البوكور_وتيلس_هل_مولتيسبيكترال_يماج": "albucore.utils.is_multispectral_image",
}

ALBUCORE_CONSTS = {
    "البوكور_FOUR": "albucore.FOUR",
    "البوكور_MAX_وبينكف_وركينج_تشانيلس": "albucore.MAX_OPENCV_WORKING_CHANNELS",
    "البوكور_MONO_تشانيل_ديمينسيونس": "albucore.MONO_CHANNEL_DIMENSIONS",
    "البوكور_NUM_MULTI_تشانيل_ديمينسيونس": "albucore.NUM_MULTI_CHANNEL_DIMENSIONS",
    "البوكور_NUM_RGB_تشانيلس": "albucore.NUM_RGB_CHANNELS",
    "البوكور_TWO": "albucore.TWO",
    "البوكور_ديكوراتورس_MONO_تشانيل_ديمينسيونس": "albucore.decorators.MONO_CHANNEL_DIMENSIONS",
    "البوكور_ديكوراتورس_NUM_MULTI_تشانيل_ديمينسيونس": "albucore.decorators.NUM_MULTI_CHANNEL_DIMENSIONS",
    "البوكور_فونكتيونس_MAX_وبينكف_وركينج_تشانيلس": "albucore.functions.MAX_OPENCV_WORKING_CHANNELS",
    "البوكور_فونكتيونس_MONO_تشانيل_ديمينسيونس": "albucore.functions.MONO_CHANNEL_DIMENSIONS",
    "البوكور_وتيلس_FOUR": "albucore.utils.FOUR",
    "البوكور_وتيلس_MAX_وبينكف_وركينج_تشانيلس": "albucore.utils.MAX_OPENCV_WORKING_CHANNELS",
    "البوكور_وتيلس_MONO_تشانيل_ديمينسيونس": "albucore.utils.MONO_CHANNEL_DIMENSIONS",
    "البوكور_وتيلس_NUM_MULTI_تشانيل_ديمينسيونس": "albucore.utils.NUM_MULTI_CHANNEL_DIMENSIONS",
    "البوكور_وتيلس_NUM_RGB_تشانيلس": "albucore.utils.NUM_RGB_CHANNELS",
    "البوكور_وتيلس_TWO": "albucore.utils.TWO",
}

IMPORT_MODULES = ['albucore', 'albucore.decorators', 'albucore.functions', 'albucore.utils']
IMPORT_CHECK = r"(?<![\w.])(?:albucore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALBUCORE_HELP = [
    "# albucore - مكتبة albucore للغة APL",
]

_ALBUCORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _albucore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALBUCORE_CONSTS:
        return ALBUCORE_CONSTS[word]
    if word in ALBUCORE_FUNCS:
        return ALBUCORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALBUCORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALBUCORE_TOKEN.sub(_albucore_replace, text)
