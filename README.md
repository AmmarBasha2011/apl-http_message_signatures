Last updated: 2026-12-05

# مكتبة http_message_signatures للغة APL

مكتبة http_message_signatures للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `http_message_signatures`.

## التثبيت

```
عمار مكتبة تحميل http_message_signatures
```

أو من داخل مشروعك:

```apl
استورد http_message_signatures
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `http_message_signatures`، فلازم تكون متسطبة:

```
pip install http-message-signatures
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 66، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست` | `http_message_signatures.digests.ContentDigest` | دالة |
| `هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_أضف` | `http_message_signatures.digests.ContentDigest.add` | دالة |
| `هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_إنشاء` | `http_message_signatures.digests.ContentDigest.create` | دالة |
| `هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_بريبار` | `http_message_signatures.digests.ContentDigest.prepare` | دالة |
| `هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_فيريفي` | `http_message_signatures.digests.ContentDigest.verify` | دالة |
| `هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_فيريفي_كومبونينتس` | `http_message_signatures.digests.ContentDigest.verify_components` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_اوثوريتي` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_authority` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_تارجيت_وري` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_target_uri` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ديكتيوناري_ميمبير` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_dictionary_member` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ريكويست_تارجيت` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_request_target` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ستاتوس` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_status` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ستشيم` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_scheme` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_كويري` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_query` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_كويري_بارامس` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_query_params` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_مسار` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_path` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ميثود` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_method` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_ريسولف` | `http_message_signatures.resolvers.HTTPSignatureComponentResolver.resolve` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_مفتاح_ريسولفير` | `http_message_signatures.resolvers.HTTPSignatureKeyResolver` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_مفتاح_ريسولفير_ريسولف_بريفات_مفتاح` | `http_message_signatures.resolvers.HTTPSignatureKeyResolver.resolve_private_key` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_مفتاح_ريسولفير_ريسولف_بوبليك_مفتاح` | `http_message_signatures.resolvers.HTTPSignatureKeyResolver.resolve_public_key` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_مابينج_مفتاح_ريسولفير` | `http_message_signatures.resolvers.MappingKeyResolver` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_مابينج_مفتاح_ريسولفير_ريسولف_بريفات_مفتاح` | `http_message_signatures.resolvers.MappingKeyResolver.resolve_private_key` | دالة |
| `هتب_ميساج_سيجناتوريس_ريسولفيرس_مابينج_مفتاح_ريسولفير_ريسولف_بوبليك_مفتاح` | `http_message_signatures.resolvers.MappingKeyResolver.resolve_public_key` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_بريباريد_سيجناتور` | `http_message_signatures.structures.PreparedSignature` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_جلب_هيدير_فيلد_أسطر` | `http_message_signatures.structures.get_header_field_lines` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_جلب_هيدير_فيلدس` | `http_message_signatures.structures.get_header_fields` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_فيريفي_نتيجة` | `http_message_signatures.structures.VerifyResult` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_كاس_ينسينسيتيف_قاموس` | `http_message_signatures.structures.CaseInsensitiveDict` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_كاس_ينسينسيتيف_قاموس_انسخ` | `http_message_signatures.structures.CaseInsensitiveDict.copy` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_كاس_ينسينسيتيف_قاموس_لوير_عناصر` | `http_message_signatures.structures.CaseInsensitiveDict.lower_items` | دالة |
| `هتب_ميساج_سيجناتوريس_ستروكتوريس_نورماليز_هيدير_قيمة` | `http_message_signatures.structures.normalize_header_value` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_سيجناتور_هاندلير` | `http_message_signatures.signatures.HTTPSignatureHandler` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير` | `http_message_signatures.signatures.HTTPMessageSigner` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_ابلي` | `http_message_signatures.signatures.HTTPMessageSigner.apply` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_بريبار` | `http_message_signatures.signatures.HTTPMessageSigner.prepare` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_سيجن` | `http_message_signatures.signatures.HTTPMessageSigner.sign` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير` | `http_message_signatures.signatures.HTTPMessageVerifier` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير_فاليدات_كريتيد_اند_ينتهي` | `http_message_signatures.signatures.HTTPMessageVerifier.validate_created_and_expires` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير_فيريفي` | `http_message_signatures.signatures.HTTPMessageVerifier.verify` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير_فيريفي_بودي` | `http_message_signatures.signatures.HTTPMessageVerifier.verify_body` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_سيجناتور_فيريفي_وارنينج` | `http_message_signatures.signatures.SignatureVerifyWarning` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_ادابت_ميساج` | `http_message_signatures.httpx2.adapt_message` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس` | `http_message_signatures.httpx2.SignatureHooks` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_اسينك_يفينت_هوكس` | `http_message_signatures.httpx2.SignatureHooks.async_event_hooks` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_سيجن_ريكويست` | `http_message_signatures.httpx2.SignatureHooks.sign_request` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_سيجن_ريكويست_اسينك` | `http_message_signatures.httpx2.SignatureHooks.sign_request_async` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_فيريفي_ريسبونس` | `http_message_signatures.httpx2.SignatureHooks.verify_response` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_فيريفي_ريسبونس_اسينك` | `http_message_signatures.httpx2.SignatureHooks.verify_response_async` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_نمط` | `http_message_signatures.httpx2.SignatureHooksMode` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_يفينت_هوكس` | `http_message_signatures.httpx2.SignatureHooks.event_hooks` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_سيجنينج_خيارات` | `http_message_signatures.httpx2.SigningOptions` | دالة |
| `هتب_ميساج_سيجناتوريس_هتبكس_2_فيريفيكاتيون_خيارات` | `http_message_signatures.httpx2.VerificationOptions` | دالة |
| `هتب_ميساج_سيجناتوريس_يكسيبتيونس_HTTP_ميساج_سيجناتوريس_استثناء` | `http_message_signatures.exceptions.HTTPMessageSignaturesException` | دالة |
| `هتب_ميساج_سيجناتوريس_يكسيبتيونس_ينفاليد_سيجناتور` | `http_message_signatures.exceptions.InvalidSignature` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيجناتور_ميدليوار` | `http_message_signatures.aiohttp.SignatureMiddleware` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيجناتور_ميدليوار_فيريفيكاتيون_ريسولتس` | `http_message_signatures.aiohttp.SignatureMiddleware.verification_results` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيجناتور_ميدليوار_نمط` | `http_message_signatures.aiohttp.SignatureMiddlewareMode` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيجنينج_خيارات` | `http_message_signatures.aiohttp.SigningOptions` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار` | `http_message_signatures.aiohttp.ServerSignatureMiddleware` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار_عند_ريسبونس_بريبار` | `http_message_signatures.aiohttp.ServerSignatureMiddleware.on_response_prepare` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار_فيريفيكاتيون_ريسولتس` | `http_message_signatures.aiohttp.ServerSignatureMiddleware.verification_results` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار_نمط` | `http_message_signatures.aiohttp.ServerSignatureMiddlewareMode` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجنينج_خيارات` | `http_message_signatures.aiohttp.ServerSigningOptions` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_فيريفيكاتيون_خيارات` | `http_message_signatures.aiohttp.ServerVerificationOptions` | دالة |
| `هتب_ميساج_سيجناتوريس_يوهتب_فيريفيكاتيون_خيارات` | `http_message_signatures.aiohttp.VerificationOptions` | دالة |
| `هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_افتراضي_سيجناتور_LABEL` | `http_message_signatures.signatures.HTTPMessageSigner.DEFAULT_SIGNATURE_LABEL` | ثابت |
