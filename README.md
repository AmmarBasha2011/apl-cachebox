Last updated: 2026-12-10

# مكتبة cachebox للغة APL

مكتبة cachebox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cachebox`.

## التثبيت

```
عمار مكتبة تحميل cachebox
```

أو من داخل مشروعك:

```apl
استورد cachebox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cachebox`، فلازم تكون متسطبة:

```
pip install cachebox
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 33، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاتشيبوكس_وتيلس_امسح_مخزّن_ذاكرة_مؤقتة` | `cachebox.utils.clear_cached_cache` | دالة |
| `كاتشيبوكس_وتيلس_بوستبروسيس_انسخ` | `cachebox.utils.postprocess_copy` | دالة |
| `كاتشيبوكس_وتيلس_بوستبروسيس_انسخ_موتابليس` | `cachebox.utils.postprocess_copy_mutables` | دالة |
| `كاتشيبوكس_وتيلس_بوستبروسيس_ديبكوبي` | `cachebox.utils.postprocess_deepcopy` | دالة |
| `كاتشيبوكس_وتيلس_بوستبروسيس_ديبكوبي_موتابليس` | `cachebox.utils.postprocess_deepcopy_mutables` | دالة |
| `كاتشيبوكس_وتيلس_جلب_مخزّن_ذاكرة_مؤقتة` | `cachebox.utils.get_cached_cache` | دالة |
| `كاتشيبوكس_وتيلس_جلب_مخزّن_ذاكرة_مؤقتة_معلومات` | `cachebox.utils.get_cached_cache_info` | دالة |
| `كاتشيبوكس_وتيلس_جلب_مخزّن_رد_نداء` | `cachebox.utils.get_cached_callback` | دالة |
| `كاتشيبوكس_وتيلس_فروزين` | `cachebox.utils.Frozen` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_أدرج` | `cachebox.utils.Frozen.insert` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_اسحب` | `cachebox.utils.Frozen.pop` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_اسحب_عنصراً` | `cachebox.utils.Frozen.popitem` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_امسح` | `cachebox.utils.Frozen.clear` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_انسخ` | `cachebox.utils.Frozen.copy` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_جلب` | `cachebox.utils.Frozen.get` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_حدّث` | `cachebox.utils.Frozen.update` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_درين` | `cachebox.utils.Frozen.drain` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_ريمينينج_حجم` | `cachebox.utils.Frozen.remaining_size` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_شرينك_إلى_فيت` | `cachebox.utils.Frozen.shrink_to_fit` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_ضبط_افتراضي` | `cachebox.utils.Frozen.setdefault` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_عناصر` | `cachebox.utils.Frozen.items` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_قيم` | `cachebox.utils.Frozen.values` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_كاباسيتي` | `cachebox.utils.Frozen.capacity` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_كورينت_حجم` | `cachebox.utils.Frozen.current_size` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_مفاتيح` | `cachebox.utils.Frozen.keys` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_هل_فول` | `cachebox.utils.Frozen.is_full` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_هل_يمبتي` | `cachebox.utils.Frozen.is_empty` | دالة |
| `كاتشيبوكس_وتيلس_فروزين_يحتوي` | `cachebox.utils.Frozen.contains` | دالة |
| `كاتشيبوكس_وتيلس_ماك_تيبيد_مفتاح` | `cachebox.utils.make_typed_key` | دالة |
| `كاتشيبوكس_وتيلس_ماك_مفتاح` | `cachebox.utils.make_key` | دالة |
| `كاتشيبوكس_وتيلس_ماك_هاش_مفتاح` | `cachebox.utils.make_hash_key` | دالة |
| `كاتشيبوكس_وتيلس_مخزّن` | `cachebox.utils.cached` | دالة |
| `كاتشيبوكس_وتيلس_هل_مخزّن` | `cachebox.utils.is_cached` | دالة |
| `كاتشيبوكس_EVENT_HIT` | `cachebox.EVENT_HIT` | ثابت |
| `كاتشيبوكس_EVENT_MISS` | `cachebox.EVENT_MISS` | ثابت |
