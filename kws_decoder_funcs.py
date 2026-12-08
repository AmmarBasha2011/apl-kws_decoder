"""مولّد تلقائياً — مكتبة kws_decoder لـ APL.

مكتبة kws_decoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kws_decoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KWS_DECODER_FUNCS = {
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير": "kws_decoder.kws_decoder.KWSDecoder",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_أضف_كلمات": "kws_decoder.kws_decoder.KWSDecoder.add_words",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_أدنى_كليب": "kws_decoder.kws_decoder.KWSDecoder.get_min_clip",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_أدنى_كيورد_سكور": "kws_decoder.kws_decoder.KWSDecoder.get_min_keyword_score",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_أقصى_جاب": "kws_decoder.kws_decoder.KWSDecoder.get_max_gap",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_الفابيت_حجم": "kws_decoder.kws_decoder.KWSDecoder.get_alphabet_size",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_بلانك_فهرس": "kws_decoder.kws_decoder.KWSDecoder.get_blank_index",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_بيتا": "kws_decoder.kws_decoder.KWSDecoder.get_beta",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_بيم_ويدث": "kws_decoder.kws_decoder.KWSDecoder.get_beam_width",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_جلب_توب_ن": "kws_decoder.kws_decoder.KWSDecoder.get_top_n",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_سيرتش": "kws_decoder.kws_decoder.KWSDecoder.search",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_أدنى_كليب": "kws_decoder.kws_decoder.KWSDecoder.set_min_clip",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_أدنى_كيورد_سكور": "kws_decoder.kws_decoder.KWSDecoder.set_min_keyword_score",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_أقصى_جاب": "kws_decoder.kws_decoder.KWSDecoder.set_max_gap",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_الفابيت_حجم": "kws_decoder.kws_decoder.KWSDecoder.set_alphabet_size",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_بلانك_فهرس": "kws_decoder.kws_decoder.KWSDecoder.set_blank_index",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_بيتا": "kws_decoder.kws_decoder.KWSDecoder.set_beta",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_بيم_ويدث": "kws_decoder.kws_decoder.KWSDecoder.set_beam_width",
    "كوس_ديكودير_كوس_ديكودير_KWS_ديكودير_ضبط_توب_ن": "kws_decoder.kws_decoder.KWSDecoder.set_top_n",
    "كوس_ديكودير_كوس_ديكودير_تري": "kws_decoder.kws_decoder.Trie",
    "كوس_ديكودير_كوس_ديكودير_تري_أضف_كلمة": "kws_decoder.kws_decoder.Trie.add_word",
    "كوس_ديكودير_كوس_ديكودير_تري_هل_بروميسينج": "kws_decoder.kws_decoder.Trie.is_promising",
    "كوس_ديكودير_كوس_ديكودير_تري_يملك_كلمة": "kws_decoder.kws_decoder.Trie.has_word",
}

KWS_DECODER_CONSTS = {
}

IMPORT_MODULES = ['kws_decoder', 'kws_decoder.kws_decoder']
IMPORT_CHECK = r"(?<![\w.])(?:kws_decoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KWS_DECODER_HELP = [
    "# kws_decoder - مكتبة kws_decoder للغة APL",
]

_KWS_DECODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kws_decoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KWS_DECODER_CONSTS:
        return KWS_DECODER_CONSTS[word]
    if word in KWS_DECODER_FUNCS:
        return KWS_DECODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KWS_DECODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KWS_DECODER_TOKEN.sub(_kws_decoder_replace, text)
