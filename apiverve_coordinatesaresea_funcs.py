"""مولّد تلقائياً — مكتبة apiverve_coordinatesaresea لـ APL.

مكتبة apiverve_coordinatesaresea للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_coordinatesaresea، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_COORDINATESARESEA_FUNCS = {
    "ابيفيرف_كورديناتيساريسي_ابي_كلينت_فاليداتيون_خطأ": "apiverve_coordinatesaresea.apiClient.ValidationError",
    "ابيفيرف_كورديناتيساريسي_ابي_كلينت_كورديناتيساريسي_API_كلينت": "apiverve_coordinatesaresea.apiClient.CoordinatesareseaAPIClient",
    "ابيفيرف_كورديناتيساريسي_ابي_كلينت_كورديناتيساريسي_API_كلينت_أغلق": "apiverve_coordinatesaresea.apiClient.CoordinatesareseaAPIClient.close",
    "ابيفيرف_كورديناتيساريسي_ابي_كلينت_كورديناتيساريسي_API_كلينت_خطأ": "apiverve_coordinatesaresea.apiClient.CoordinatesareseaAPIClientError",
    "ابيفيرف_كورديناتيساريسي_ابي_كلينت_كورديناتيساريسي_API_كلينت_يكسيكوت": "apiverve_coordinatesaresea.apiClient.CoordinatesareseaAPIClient.execute",
    "ابيفيرف_كورديناتيساريسي_يكسيبتيونس_كورديناتيساريسي_كورديناتيس_ار_سي_API_خطأ": "apiverve_coordinatesaresea.exceptions.CoordinatesareseaCoordinatesAreSeaAPIError",
}

APIVERVE_COORDINATESARESEA_CONSTS = {
}

IMPORT_MODULES = ['apiverve_coordinatesaresea', 'apiverve_coordinatesaresea.apiClient', 'apiverve_coordinatesaresea.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_coordinatesaresea)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_COORDINATESARESEA_HELP = [
    "# apiverve_coordinatesaresea - مكتبة apiverve_coordinatesaresea للغة APL",
]

_APIVERVE_COORDINATESARESEA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_coordinatesaresea_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_COORDINATESARESEA_CONSTS:
        return APIVERVE_COORDINATESARESEA_CONSTS[word]
    if word in APIVERVE_COORDINATESARESEA_FUNCS:
        return APIVERVE_COORDINATESARESEA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_COORDINATESARESEA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_COORDINATESARESEA_TOKEN.sub(_apiverve_coordinatesaresea_replace, text)
