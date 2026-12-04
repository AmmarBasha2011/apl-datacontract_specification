"""مولّد تلقائياً — مكتبة datacontract_specification لـ APL.

مكتبة datacontract_specification للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datacontract_specification، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATACONTRACT_SPECIFICATION_FUNCS = {
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_افيلابيليتي": "datacontract_specification.model.Availability",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_باكوب": "datacontract_specification.model.Backup",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_بوليسي": "datacontract_specification.model.Policy",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_بيانات_كونتراكت_سبيسيفيكاتيون": "datacontract_specification.model.DataContractSpecification",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_بيانات_كونتراكت_سبيسيفيكاتيون_إلى_يامل": "datacontract_specification.model.DataContractSpecification.to_yaml",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_بيانات_كونتراكت_سبيسيفيكاتيون_جسون_ستشيما": "datacontract_specification.model.DataContractSpecification.json_schema",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_بيانات_كونتراكت_سبيسيفيكاتيون_فروم_ملف": "datacontract_specification.model.DataContractSpecification.from_file",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_بيانات_كونتراكت_سبيسيفيكاتيون_فروم_نص": "datacontract_specification.model.DataContractSpecification.from_string",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_ترانسفورماتيون": "datacontract_specification.model.Transformation",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_تيرمس": "datacontract_specification.model.Terms",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_ديبريكاتيد_كواليتي": "datacontract_specification.model.DeprecatedQuality",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_ديفينيتيون": "datacontract_specification.model.Definition",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_ريتينتيون": "datacontract_specification.model.Retention",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_سوبورت": "datacontract_specification.model.Support",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_سيرفير": "datacontract_specification.model.Server",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_سيرفير_رول": "datacontract_specification.model.ServerRole",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_سيرفيك_ليفيل": "datacontract_specification.model.ServiceLevel",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_فريشنيس": "datacontract_specification.model.Freshness",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_فريكوينسي": "datacontract_specification.model.Frequency",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_فيلد": "datacontract_specification.model.Field",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_كواليتي": "datacontract_specification.model.Quality",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_كونتاكت": "datacontract_specification.model.Contact",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_لاتينسي": "datacontract_specification.model.Latency",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_لينيج": "datacontract_specification.model.Lineage",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_معلومات": "datacontract_specification.model.Info",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_موديل": "datacontract_specification.model.Model",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_يكسامبل": "datacontract_specification.model.Example",
    "داتاكونتراكت_سبيسيفيكاتيون_موديل_ينبوت_فيلد": "datacontract_specification.model.InputField",
}

DATACONTRACT_SPECIFICATION_CONSTS = {
}

IMPORT_MODULES = ['datacontract_specification', 'datacontract_specification.model']
IMPORT_CHECK = r"(?<![\w.])(?:datacontract_specification)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATACONTRACT_SPECIFICATION_HELP = [
    "# datacontract_specification - مكتبة datacontract_specification للغة APL",
]

_DATACONTRACT_SPECIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datacontract_specification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATACONTRACT_SPECIFICATION_CONSTS:
        return DATACONTRACT_SPECIFICATION_CONSTS[word]
    if word in DATACONTRACT_SPECIFICATION_FUNCS:
        return DATACONTRACT_SPECIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATACONTRACT_SPECIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATACONTRACT_SPECIFICATION_TOKEN.sub(_datacontract_specification_replace, text)
