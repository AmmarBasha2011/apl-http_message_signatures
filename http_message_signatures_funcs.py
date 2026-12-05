"""مولّد تلقائياً — مكتبة http_message_signatures لـ APL.

مكتبة http_message_signatures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية http_message_signatures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTP_MESSAGE_SIGNATURES_FUNCS = {
    "هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست": "http_message_signatures.digests.ContentDigest",
    "هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_أضف": "http_message_signatures.digests.ContentDigest.add",
    "هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_إنشاء": "http_message_signatures.digests.ContentDigest.create",
    "هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_بريبار": "http_message_signatures.digests.ContentDigest.prepare",
    "هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_فيريفي": "http_message_signatures.digests.ContentDigest.verify",
    "هتب_ميساج_سيجناتوريس_ديجيستس_كونتينت_ديجيست_فيريفي_كومبونينتس": "http_message_signatures.digests.ContentDigest.verify_components",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير": "http_message_signatures.resolvers.HTTPSignatureComponentResolver",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_اوثوريتي": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_authority",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_تارجيت_وري": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_target_uri",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ديكتيوناري_ميمبير": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_dictionary_member",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ريكويست_تارجيت": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_request_target",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ستاتوس": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_status",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ستشيم": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_scheme",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_كويري": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_query",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_كويري_بارامس": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_query_params",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_مسار": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_path",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_جلب_ميثود": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.get_method",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_كومبونينت_ريسولفير_ريسولف": "http_message_signatures.resolvers.HTTPSignatureComponentResolver.resolve",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_مفتاح_ريسولفير": "http_message_signatures.resolvers.HTTPSignatureKeyResolver",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_مفتاح_ريسولفير_ريسولف_بريفات_مفتاح": "http_message_signatures.resolvers.HTTPSignatureKeyResolver.resolve_private_key",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_HTTP_سيجناتور_مفتاح_ريسولفير_ريسولف_بوبليك_مفتاح": "http_message_signatures.resolvers.HTTPSignatureKeyResolver.resolve_public_key",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_مابينج_مفتاح_ريسولفير": "http_message_signatures.resolvers.MappingKeyResolver",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_مابينج_مفتاح_ريسولفير_ريسولف_بريفات_مفتاح": "http_message_signatures.resolvers.MappingKeyResolver.resolve_private_key",
    "هتب_ميساج_سيجناتوريس_ريسولفيرس_مابينج_مفتاح_ريسولفير_ريسولف_بوبليك_مفتاح": "http_message_signatures.resolvers.MappingKeyResolver.resolve_public_key",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_بريباريد_سيجناتور": "http_message_signatures.structures.PreparedSignature",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_جلب_هيدير_فيلد_أسطر": "http_message_signatures.structures.get_header_field_lines",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_جلب_هيدير_فيلدس": "http_message_signatures.structures.get_header_fields",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_فيريفي_نتيجة": "http_message_signatures.structures.VerifyResult",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_كاس_ينسينسيتيف_قاموس": "http_message_signatures.structures.CaseInsensitiveDict",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_كاس_ينسينسيتيف_قاموس_انسخ": "http_message_signatures.structures.CaseInsensitiveDict.copy",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_كاس_ينسينسيتيف_قاموس_لوير_عناصر": "http_message_signatures.structures.CaseInsensitiveDict.lower_items",
    "هتب_ميساج_سيجناتوريس_ستروكتوريس_نورماليز_هيدير_قيمة": "http_message_signatures.structures.normalize_header_value",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_سيجناتور_هاندلير": "http_message_signatures.signatures.HTTPSignatureHandler",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير": "http_message_signatures.signatures.HTTPMessageSigner",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_ابلي": "http_message_signatures.signatures.HTTPMessageSigner.apply",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_بريبار": "http_message_signatures.signatures.HTTPMessageSigner.prepare",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_سيجن": "http_message_signatures.signatures.HTTPMessageSigner.sign",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير": "http_message_signatures.signatures.HTTPMessageVerifier",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير_فاليدات_كريتيد_اند_ينتهي": "http_message_signatures.signatures.HTTPMessageVerifier.validate_created_and_expires",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير_فيريفي": "http_message_signatures.signatures.HTTPMessageVerifier.verify",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_فيريفير_فيريفي_بودي": "http_message_signatures.signatures.HTTPMessageVerifier.verify_body",
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_سيجناتور_فيريفي_وارنينج": "http_message_signatures.signatures.SignatureVerifyWarning",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_ادابت_ميساج": "http_message_signatures.httpx2.adapt_message",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس": "http_message_signatures.httpx2.SignatureHooks",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_اسينك_يفينت_هوكس": "http_message_signatures.httpx2.SignatureHooks.async_event_hooks",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_سيجن_ريكويست": "http_message_signatures.httpx2.SignatureHooks.sign_request",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_سيجن_ريكويست_اسينك": "http_message_signatures.httpx2.SignatureHooks.sign_request_async",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_فيريفي_ريسبونس": "http_message_signatures.httpx2.SignatureHooks.verify_response",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_فيريفي_ريسبونس_اسينك": "http_message_signatures.httpx2.SignatureHooks.verify_response_async",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_نمط": "http_message_signatures.httpx2.SignatureHooksMode",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجناتور_هوكس_يفينت_هوكس": "http_message_signatures.httpx2.SignatureHooks.event_hooks",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_سيجنينج_خيارات": "http_message_signatures.httpx2.SigningOptions",
    "هتب_ميساج_سيجناتوريس_هتبكس_2_فيريفيكاتيون_خيارات": "http_message_signatures.httpx2.VerificationOptions",
    "هتب_ميساج_سيجناتوريس_يكسيبتيونس_HTTP_ميساج_سيجناتوريس_استثناء": "http_message_signatures.exceptions.HTTPMessageSignaturesException",
    "هتب_ميساج_سيجناتوريس_يكسيبتيونس_ينفاليد_سيجناتور": "http_message_signatures.exceptions.InvalidSignature",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيجناتور_ميدليوار": "http_message_signatures.aiohttp.SignatureMiddleware",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيجناتور_ميدليوار_فيريفيكاتيون_ريسولتس": "http_message_signatures.aiohttp.SignatureMiddleware.verification_results",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيجناتور_ميدليوار_نمط": "http_message_signatures.aiohttp.SignatureMiddlewareMode",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيجنينج_خيارات": "http_message_signatures.aiohttp.SigningOptions",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار": "http_message_signatures.aiohttp.ServerSignatureMiddleware",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار_عند_ريسبونس_بريبار": "http_message_signatures.aiohttp.ServerSignatureMiddleware.on_response_prepare",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار_فيريفيكاتيون_ريسولتس": "http_message_signatures.aiohttp.ServerSignatureMiddleware.verification_results",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجناتور_ميدليوار_نمط": "http_message_signatures.aiohttp.ServerSignatureMiddlewareMode",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_سيجنينج_خيارات": "http_message_signatures.aiohttp.ServerSigningOptions",
    "هتب_ميساج_سيجناتوريس_يوهتب_سيرفير_فيريفيكاتيون_خيارات": "http_message_signatures.aiohttp.ServerVerificationOptions",
    "هتب_ميساج_سيجناتوريس_يوهتب_فيريفيكاتيون_خيارات": "http_message_signatures.aiohttp.VerificationOptions",
}

HTTP_MESSAGE_SIGNATURES_CONSTS = {
    "هتب_ميساج_سيجناتوريس_سيجناتوريس_HTTP_ميساج_سيجنير_افتراضي_سيجناتور_LABEL": "http_message_signatures.signatures.HTTPMessageSigner.DEFAULT_SIGNATURE_LABEL",
}

IMPORT_MODULES = ['http_message_signatures', 'http_message_signatures.aiohttp', 'http_message_signatures.digests', 'http_message_signatures.exceptions', 'http_message_signatures.httpx2', 'http_message_signatures.resolvers', 'http_message_signatures.signatures', 'http_message_signatures.structures']
IMPORT_CHECK = r"(?<![\w.])(?:http_message_signatures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTP_MESSAGE_SIGNATURES_HELP = [
    "# http_message_signatures - مكتبة http_message_signatures للغة APL",
]

_HTTP_MESSAGE_SIGNATURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _http_message_signatures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTP_MESSAGE_SIGNATURES_CONSTS:
        return HTTP_MESSAGE_SIGNATURES_CONSTS[word]
    if word in HTTP_MESSAGE_SIGNATURES_FUNCS:
        return HTTP_MESSAGE_SIGNATURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTP_MESSAGE_SIGNATURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTP_MESSAGE_SIGNATURES_TOKEN.sub(_http_message_signatures_replace, text)
