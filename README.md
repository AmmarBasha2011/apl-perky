# مكتبة perky للغة APL

مكتبة perky للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `perky`.

## التثبيت

```
عمار مكتبة تحميل perky
```

أو من داخل مشروعك:

```apl
استورد perky
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `perky`، فلازم تكون متسطبة:

```
pip install perky
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 22، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيركي_بارسير` | `perky.Parser` | دالة |
| `بيركي_بارسير_بارس` | `perky.Parser.parse` | دالة |
| `بيركي_براجما_تضمين` | `perky.pragma_include` | دالة |
| `بيركي_حمّل` | `perky.load` | دالة |
| `بيركي_دومبس` | `perky.dumps` | دالة |
| `بيركي_سيرياليزير` | `perky.Serializer` | دالة |
| `بيركي_سيرياليزير_دومبس` | `perky.Serializer.dumps` | دالة |
| `بيركي_سيرياليزير_ريسيت` | `perky.Serializer.reset` | دالة |
| `بيركي_سيرياليزير_سيرياليز` | `perky.Serializer.serialize` | دالة |
| `بيركي_سيرياليزير_سيرياليز_تيكستبلوك` | `perky.Serializer.serialize_textblock` | دالة |
| `بيركي_سيرياليزير_سيرياليز_قائمة` | `perky.Serializer.serialize_list` | دالة |
| `بيركي_سيرياليزير_سيرياليز_قاموس` | `perky.Serializer.serialize_dict` | دالة |
| `بيركي_سيرياليزير_سيرياليز_قيمة` | `perky.Serializer.serialize_value` | دالة |
| `بيركي_سيرياليزير_سيرياليز_كوتيد_نص` | `perky.Serializer.serialize_quoted_string` | دالة |
| `بيركي_سيرياليزير_كوتيد_نص` | `perky.Serializer.quoted_string` | دالة |
| `بيركي_سيرياليزير_نيولين` | `perky.Serializer.newline` | دالة |
| `بيركي_فرّغ` | `perky.dump` | دالة |
| `بيركي_لودس` | `perky.loads` | دالة |
| `بيركي_وتيليتي_ريس_فورمات_خطأ_يف_خطأ` | `perky.utility.raise_format_error_if_false` | دالة |
| `بيركي_وتيليتي_فورمات_خطأ` | `perky.utility.FormatError` | دالة |
| `بيركي_وتيليتي_ميرج_ديكتس_اند_ليستس` | `perky.utility.merge_dicts_and_lists` | دالة |
| `بيركي_يكسبورت` | `perky.export` | دالة |
| `بيركي_EMPTY_CURLY_براسيس` | `perky.EMPTY_CURLY_BRACES` | ثابت |
| `بيركي_EMPTY_سكوار_براكيتس` | `perky.EMPTY_SQUARE_BRACKETS` | ثابت |
| `بيركي_LEFT_CURLY_BRACE` | `perky.LEFT_CURLY_BRACE` | ثابت |
| `بيركي_LEFT_سكوار_براكيت` | `perky.LEFT_SQUARE_BRACKET` | ثابت |
| `بيركي_RIGHT_CURLY_BRACE` | `perky.RIGHT_CURLY_BRACE` | ثابت |
| `بيركي_RIGHT_سكوار_براكيت` | `perky.RIGHT_SQUARE_BRACKET` | ثابت |
| `بيركي_تريبل_داوبل_QUOTE` | `perky.TRIPLE_DOUBLE_QUOTE` | ثابت |
| `بيركي_تريبل_سينجل_QUOTE` | `perky.TRIPLE_SINGLE_QUOTE` | ثابت |
| `بيركي_داوبل_QUOTE` | `perky.DOUBLE_QUOTE` | ثابت |
| `بيركي_رقم_SIGN` | `perky.NUMBER_SIGN` | ثابت |
| `بيركي_سينجل_QUOTE` | `perky.SINGLE_QUOTE` | ثابت |
| `بيركي_كومينت` | `perky.COMMENT` | ثابت |
| `بيركي_نص` | `perky.STRING` | ثابت |
| `بيركي_وهيتيسباك` | `perky.WHITESPACE` | ثابت |
| `بيركي_يكوالس` | `perky.EQUALS` | ثابت |
