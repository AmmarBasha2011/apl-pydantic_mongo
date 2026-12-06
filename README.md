# مكتبة pydantic_mongo للغة APL

مكتبة pydantic_mongo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantic_mongo`.

## التثبيت

```
عمار مكتبة تحميل pydantic_mongo
```

أو من داخل مشروعك:

```apl
استورد pydantic_mongo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantic_mongo`، فلازم تكون متسطبة:

```
pip install pydantic-mongo
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري` | `pydantic_mongo.base_abstract_repository.BaseAbstractRepository` | دالة |
| `بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_إلى_دوكومينت` | `pydantic_mongo.base_abstract_repository.BaseAbstractRepository.to_document` | دالة |
| `بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_إلى_موديل` | `pydantic_mongo.base_abstract_repository.BaseAbstractRepository.to_model` | دالة |
| `بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_إلى_موديل_كوستوم` | `pydantic_mongo.base_abstract_repository.BaseAbstractRepository.to_model_custom` | دالة |
| `بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_أساس_مجرد_ريبوسيتوري_جلب_باجيناتيون_كويري` | `pydantic_mongo.base_abstract_repository.BaseAbstractRepository.get_pagination_query` | دالة |
| `بيدانتيك_مونجو_أساس_مجرد_ريبوسيتوري_موديل_ويث_يد` | `pydantic_mongo.base_abstract_repository.ModelWithId` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_احذف` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.delete` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_احذف_حسب_يد` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.delete_by_id` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_باجينات` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.paginate` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_باجينات_ويث_اوتبوت_نوع` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.paginate_with_output_type` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_حسب` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_by` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_حسب_ويث_اوتبوت_نوع` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_by_with_output_type` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_واحد_حسب` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_one_by` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جد_واحد_حسب_يد` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.find_one_by_id` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_جلب_كوليكتيون` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.get_collection` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_ساف` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.save` | دالة |
| `بيدانتيك_مونجو_اسينك_مجرد_ريبوسيتوري_اسينك_مجرد_ريبوسيتوري_ساف_كثير` | `pydantic_mongo.async_abstract_repository.AsyncAbstractRepository.save_many` | دالة |
| `بيدانتيك_مونجو_باجيناتيون_جلب_باجيناتيون_كورسور_بيلود` | `pydantic_mongo.pagination.get_pagination_cursor_payload` | دالة |
| `بيدانتيك_مونجو_باجيناتيون_ديكود_باجيناتيون_كورسور` | `pydantic_mongo.pagination.decode_pagination_cursor` | دالة |
| `بيدانتيك_مونجو_باجيناتيون_يدج` | `pydantic_mongo.pagination.Edge` | دالة |
| `بيدانتيك_مونجو_باجيناتيون_ينكود_باجيناتيون_كورسور` | `pydantic_mongo.pagination.encode_pagination_cursor` | دالة |
| `بيدانتيك_مونجو_فيلدس_وبجيكت_يد_انوتاتيون` | `pydantic_mongo.fields.ObjectIdAnnotation` | دالة |
| `بيدانتيك_مونجو_فيلدس_وبجيكت_يد_انوتاتيون_فاليدات` | `pydantic_mongo.fields.ObjectIdAnnotation.validate` | دالة |
| `بيدانتيك_مونجو_فيلدس_وبجيكت_يد_فيلد` | `pydantic_mongo.fields.ObjectIdField` | دالة |
| `بيدانتيك_مونجو_فيلدس_ينوم_انوتاتيون` | `pydantic_mongo.fields.EnumAnnotation` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري` | `pydantic_mongo.abstract_repository.AbstractRepository` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_احذف` | `pydantic_mongo.abstract_repository.AbstractRepository.delete` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_احذف_حسب_يد` | `pydantic_mongo.abstract_repository.AbstractRepository.delete_by_id` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_باجينات` | `pydantic_mongo.abstract_repository.AbstractRepository.paginate` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_باجينات_ويث_اوتبوت_نوع` | `pydantic_mongo.abstract_repository.AbstractRepository.paginate_with_output_type` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_حسب` | `pydantic_mongo.abstract_repository.AbstractRepository.find_by` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_حسب_ويث_اوتبوت_نوع` | `pydantic_mongo.abstract_repository.AbstractRepository.find_by_with_output_type` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_واحد_حسب` | `pydantic_mongo.abstract_repository.AbstractRepository.find_one_by` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جد_واحد_حسب_يد` | `pydantic_mongo.abstract_repository.AbstractRepository.find_one_by_id` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_جلب_كوليكتيون` | `pydantic_mongo.abstract_repository.AbstractRepository.get_collection` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_ساف` | `pydantic_mongo.abstract_repository.AbstractRepository.save` | دالة |
| `بيدانتيك_مونجو_مجرد_ريبوسيتوري_مجرد_ريبوسيتوري_ساف_كثير` | `pydantic_mongo.abstract_repository.AbstractRepository.save_many` | دالة |
| `بيدانتيك_مونجو_يرورس_باجيناتيون_خطأ` | `pydantic_mongo.errors.PaginationError` | دالة |
| `بيدانتيك_مونجو_يرورس_بيدانتيك_مونجو_خطأ` | `pydantic_mongo.errors.PydanticMongoError` | دالة |
