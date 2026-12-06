"""مولّد تلقائياً — مكتبة pydantic_mongo لـ APL.

مكتبة pydantic_mongo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_mongo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_MONGO_FUNCS = {
    "بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري": "pydantic_mongo.base_abstract_repository.BaseAbstractRepository",
    "بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_إلى_دوكومينت": "pydantic_mongo.base_abstract_repository.BaseAbstractRepository.to_document",
    "بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_إلى_موديل": "pydantic_mongo.base_abstract_repository.BaseAbstractRepository.to_model",
    "بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_إلى_موديل_كوستوم": "pydantic_mongo.base_abstract_repository.BaseAbstractRepository.to_model_custom",
    "بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_جلب_باجيناتيون_كويري": "pydantic_mongo.base_abstract_repository.BaseAbstractRepository.get_pagination_query",
    "بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_موديل_ويث_يد": "pydantic_mongo.base_abstract_repository.ModelWithId",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_احذف": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.delete",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_احذف_حسب_يد": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.delete_by_id",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_باجينات": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.paginate",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_باجينات_ويث_اوتبوت_نوع": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.paginate_with_output_type",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_حسب": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_by",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_حسب_ويث_اوتبوت_نوع": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_by_with_output_type",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_واحد_حسب": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_one_by",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_واحد_حسب_يد": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_one_by_id",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جلب_كوليكتيون": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.get_collection",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_ساف": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.save",
    "بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_ساف_كثير": "pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.save_many",
    "بيدانتيك_مونجو_باجيناتيون_جلب_باجيناتيون_كورسور_بيلود": "pydantic_mongo.pagination.get_pagination_cursor_payload",
    "بيدانتيك_مونجو_باجيناتيون_ديكود_باجيناتيون_كورسور": "pydantic_mongo.pagination.decode_pagination_cursor",
    "بيدانتيك_مونجو_باجيناتيون_يدج": "pydantic_mongo.pagination.Edge",
    "بيدانتيك_مونجو_باجيناتيون_ينكود_باجيناتيون_كورسور": "pydantic_mongo.pagination.encode_pagination_cursor",
    "بيدانتيك_مونجو_فيلدس_وبجيكت_يد_انوتاتيون": "pydantic_mongo.fields.ObjectIdAnnotation",
    "بيدانتيك_مونجو_فيلدس_وبجيكت_يد_انوتاتيون_فاليدات": "pydantic_mongo.fields.ObjectIdAnnotation.validate",
    "بيدانتيك_مونجو_فيلدس_وبجيكت_يد_فيلد": "pydantic_mongo.fields.ObjectIdField",
    "بيدانتيك_مونجو_فيلدس_ينوم_انوتاتيون": "pydantic_mongo.fields.EnumAnnotation",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري": "pydantic_mongo.abstract_repository.AbstractRepository",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_احذف": "pydantic_mongo.abstract_repository.AbstractRepository.delete",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_احذف_حسب_يد": "pydantic_mongo.abstract_repository.AbstractRepository.delete_by_id",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_باجينات": "pydantic_mongo.abstract_repository.AbstractRepository.paginate",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_باجينات_ويث_اوتبوت_نوع": "pydantic_mongo.abstract_repository.AbstractRepository.paginate_with_output_type",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_حسب": "pydantic_mongo.abstract_repository.AbstractRepository.find_by",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_حسب_ويث_اوتبوت_نوع": "pydantic_mongo.abstract_repository.AbstractRepository.find_by_with_output_type",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_واحد_حسب": "pydantic_mongo.abstract_repository.AbstractRepository.find_one_by",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_واحد_حسب_يد": "pydantic_mongo.abstract_repository.AbstractRepository.find_one_by_id",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جلب_كوليكتيون": "pydantic_mongo.abstract_repository.AbstractRepository.get_collection",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_ساف": "pydantic_mongo.abstract_repository.AbstractRepository.save",
    "بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_ساف_كثير": "pydantic_mongo.abstract_repository.AbstractRepository.save_many",
    "بيدانتيك_مونجو_يرورس_باجيناتيون_خطأ": "pydantic_mongo.errors.PaginationError",
    "بيدانتيك_مونجو_يرورس_بيدانتيك_مونجو_خطأ": "pydantic_mongo.errors.PydanticMongoError",
}

PYDANTIC_MONGO_CONSTS = {
}

IMPORT_MODULES = ['pydantic_mongo', 'pydantic_mongo.abstract_repository', 'pydantic_mongo.async_abstract_repository', 'pydantic_mongo.base_abstract_repository', 'pydantic_mongo.errors', 'pydantic_mongo.fields', 'pydantic_mongo.pagination']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_mongo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_MONGO_HELP = [
    "# pydantic_mongo - مكتبة pydantic_mongo للغة APL",
]

_PYDANTIC_MONGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_mongo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_MONGO_CONSTS:
        return PYDANTIC_MONGO_CONSTS[word]
    if word in PYDANTIC_MONGO_FUNCS:
        return PYDANTIC_MONGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_MONGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_MONGO_TOKEN.sub(_pydantic_mongo_replace, text)
