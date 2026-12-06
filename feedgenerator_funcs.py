"""مولّد تلقائياً — مكتبة feedgenerator لـ APL.

مكتبة feedgenerator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية feedgenerator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEEDGENERATOR_FUNCS = {
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_تاريخ": "feedgenerator.django.utils.datetime_safe.date",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_تاريخ_سترفتيم": "feedgenerator.django.utils.datetime_safe.date.strftime",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_تاريخ_ووقت": "feedgenerator.django.utils.datetime_safe.datetime",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_تاريخ_ووقت_تاريخ": "feedgenerator.django.utils.datetime_safe.datetime.date",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_تاريخ_ووقت_سترفتيم": "feedgenerator.django.utils.datetime_safe.datetime.strftime",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_تاريخ_ووقت_كومبين": "feedgenerator.django.utils.datetime_safe.datetime.combine",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_جديد_تاريخ": "feedgenerator.django.utils.datetime_safe.new_date",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_جديد_تاريخ_ووقت": "feedgenerator.django.utils.datetime_safe.new_datetime",
    "فيدجينيراتور_دجانجو_وتيلس_تاريخ_ووقت_ساف_سترفتيم": "feedgenerator.django.utils.datetime_safe.strftime",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_بروميس": "feedgenerator.django.utils.functional.Promise",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_جديد_ميثود_بروكسي": "feedgenerator.django.utils.functional.new_method_proxy",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_سيمبل_كسول_وبجيكت": "feedgenerator.django.utils.functional.SimpleLazyObject",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_قسّم": "feedgenerator.django.utils.functional.partition",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_كسول": "feedgenerator.django.utils.functional.lazy",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_كسول_وبجيكت": "feedgenerator.django.utils.functional.LazyObject",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_كلاسبروبيرتي": "feedgenerator.django.utils.functional.classproperty",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_كلاسبروبيرتي_جيتير": "feedgenerator.django.utils.functional.classproperty.getter",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_كيب_كسول": "feedgenerator.django.utils.functional.keep_lazy",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_كيب_كسول_نص": "feedgenerator.django.utils.functional.keep_lazy_text",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_لازيستر": "feedgenerator.django.utils.functional.lazystr",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_مخزّن_بروبيرتي": "feedgenerator.django.utils.functional.cached_property",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_مخزّن_بروبيرتي_فونك": "feedgenerator.django.utils.functional.cached_property.func",
    "فيدجينيراتور_دجانجو_وتيلس_فونكتيونال_ونبيكل_لازيوبجيكت": "feedgenerator.django.utils.functional.unpickle_lazyobject",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_اتوم_1_فيد": "feedgenerator.django.utils.feedgenerator.Atom1Feed",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_اتوم_1_فيد_أضف_روت_يليمينتس": "feedgenerator.django.utils.feedgenerator.Atom1Feed.add_root_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_اتوم_1_فيد_أضف_عنصر_يليمينتس": "feedgenerator.django.utils.feedgenerator.Atom1Feed.add_item_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_اتوم_1_فيد_اكتب": "feedgenerator.django.utils.feedgenerator.Atom1Feed.write",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_اتوم_1_فيد_اكتب_عناصر": "feedgenerator.django.utils.feedgenerator.Atom1Feed.write_items",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_اتوم_1_فيد_روت_اتريبوتيس": "feedgenerator.django.utils.feedgenerator.Atom1Feed.root_attributes",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_جلب_تاج_وري": "feedgenerator.django.utils.feedgenerator.get_tag_uri",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_201_ريف_2_فيد": "feedgenerator.django.utils.feedgenerator.Rss201rev2Feed",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_201_ريف_2_فيد_أضف_عنصر_يليمينتس": "feedgenerator.django.utils.feedgenerator.Rss201rev2Feed.add_item_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد": "feedgenerator.django.utils.feedgenerator.RssFeed",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد_أضف_روت_يليمينتس": "feedgenerator.django.utils.feedgenerator.RssFeed.add_root_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد_أضف_ستيليشيتس": "feedgenerator.django.utils.feedgenerator.RssFeed.add_stylesheets",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد_اكتب": "feedgenerator.django.utils.feedgenerator.RssFeed.write",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد_اكتب_عناصر": "feedgenerator.django.utils.feedgenerator.RssFeed.write_items",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد_رس_اتريبوتيس": "feedgenerator.django.utils.feedgenerator.RssFeed.rss_attributes",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_فيد_نهاية_تشانيل_يليمينت": "feedgenerator.django.utils.feedgenerator.RssFeed.endChannelElement",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_وسيرلاند_091_فيد": "feedgenerator.django.utils.feedgenerator.RssUserland091Feed",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رس_وسيرلاند_091_فيد_أضف_عنصر_يليمينتس": "feedgenerator.django.utils.feedgenerator.RssUserland091Feed.add_item_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رفك_2822_تاريخ": "feedgenerator.django.utils.feedgenerator.rfc2822_date",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_رفك_3339_تاريخ": "feedgenerator.django.utils.feedgenerator.rfc3339_date",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_ستيليشيت": "feedgenerator.django.utils.feedgenerator.Stylesheet",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد": "feedgenerator.django.utils.feedgenerator.SyndicationFeed",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_أضف_روت_يليمينتس": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.add_root_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_أضف_ستيليشيتس": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.add_stylesheets",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_أضف_عنصر": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.add_item",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_أضف_عنصر_يليمينتس": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.add_item_elements",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_اكتب": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.write",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_اكتب_نص": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.writeString",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_روت_اتريبوتيس": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.root_attributes",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_عنصر_اتريبوتيس": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.item_attributes",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_لاتيست_بوست_تاريخ": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.latest_post_date",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_سينديكاتيون_فيد_نوم_عناصر": "feedgenerator.django.utils.feedgenerator.SyndicationFeed.num_items",
    "فيدجينيراتور_دجانجو_وتيلس_فيدجينيراتور_ينكلوسور": "feedgenerator.django.utils.feedgenerator.Enclosure",
    "فيدجينيراتور_دجانجو_وتيلس_كسملوتيلس_سيمبلير_XML_جينيراتور": "feedgenerator.django.utils.xmlutils.SimplerXMLGenerator",
    "فيدجينيراتور_دجانجو_وتيلس_كسملوتيلس_سيمبلير_XML_جينيراتور_أضف_كويك_يليمينت": "feedgenerator.django.utils.xmlutils.SimplerXMLGenerator.addQuickElement",
    "فيدجينيراتور_دجانجو_وتيلس_كسملوتيلس_سيمبلير_XML_جينيراتور_بدء_يليمينت": "feedgenerator.django.utils.xmlutils.SimplerXMLGenerator.startElement",
    "فيدجينيراتور_دجانجو_وتيلس_كسملوتيلس_سيمبلير_XML_جينيراتور_تشاراكتيرس": "feedgenerator.django.utils.xmlutils.SimplerXMLGenerator.characters",
    "فيدجينيراتور_دجانجو_وتيلس_كسملوتيلس_ونسيرياليزابل_كونتينت_خطأ": "feedgenerator.django.utils.xmlutils.UnserializableContentError",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_بونيكود": "feedgenerator.django.utils.encoding.punycode",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_جلب_سيستيم_ينكودينج": "feedgenerator.django.utils.encoding.get_system_encoding",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_دجانجو_ونيكود_ديكود_خطأ": "feedgenerator.django.utils.encoding.DjangoUnicodeDecodeError",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_ريبيرسينت_بروكين_ونيكود": "feedgenerator.django.utils.encoding.repercent_broken_unicode",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_سمارت_بايتات": "feedgenerator.django.utils.encoding.smart_bytes",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_سمارت_نص": "feedgenerator.django.utils.encoding.smart_str",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_فورك_بايتات": "feedgenerator.django.utils.encoding.force_bytes",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_فورك_نص": "feedgenerator.django.utils.encoding.force_str",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_فيليباث_إلى_وري": "feedgenerator.django.utils.encoding.filepath_to_uri",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_هل_بروتيكتيد_نوع": "feedgenerator.django.utils.encoding.is_protected_type",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_وري_إلى_يري": "feedgenerator.django.utils.encoding.uri_to_iri",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_يري_إلى_وري": "feedgenerator.django.utils.encoding.iri_to_uri",
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_يسكاب_وري_مسار": "feedgenerator.django.utils.encoding.escape_uri_path",
}

FEEDGENERATOR_CONSTS = {
    "فيدجينيراتور_دجانجو_وتيلس_ينكودينج_افتراضي_لغة_ينكودينج": "feedgenerator.django.utils.encoding.DEFAULT_LOCALE_ENCODING",
}

IMPORT_MODULES = ['feedgenerator', 'feedgenerator.django.utils.datetime_safe', 'feedgenerator.django.utils.encoding', 'feedgenerator.django.utils.feedgenerator', 'feedgenerator.django.utils.functional', 'feedgenerator.django.utils.xmlutils']
IMPORT_CHECK = r"(?<![\w.])(?:feedgenerator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEEDGENERATOR_HELP = [
    "# feedgenerator - مكتبة feedgenerator للغة APL",
]

_FEEDGENERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _feedgenerator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEEDGENERATOR_CONSTS:
        return FEEDGENERATOR_CONSTS[word]
    if word in FEEDGENERATOR_FUNCS:
        return FEEDGENERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEEDGENERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEEDGENERATOR_TOKEN.sub(_feedgenerator_replace, text)
