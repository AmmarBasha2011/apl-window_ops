"""مولّد تلقائياً — مكتبة window_ops لـ APL.

مكتبة window_ops للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية window_ops، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WINDOW_OPS_FUNCS = {
    "نافذة_وبس_ونلين_EWM_متوسط": "window_ops.online.EWMMean",
    "نافذة_وبس_ونلين_EWM_متوسط_حدّث": "window_ops.online.EWMMean.update",
    "نافذة_وبس_ونلين_EWM_متوسط_فيت_ترانسفورم": "window_ops.online.EWMMean.fit_transform",
    "نافذة_وبس_ونلين_أساس_سيسونال_يكسباندينج": "window_ops.online.BaseSeasonalExpanding",
    "نافذة_وبس_ونلين_أساس_سيسونال_يكسباندينج_حدّث": "window_ops.online.BaseSeasonalExpanding.update",
    "نافذة_وبس_ونلين_أساس_سيسونال_يكسباندينج_فيت_ترانسفورم": "window_ops.online.BaseSeasonalExpanding.fit_transform",
    "نافذة_وبس_ونلين_أساس_ونلين_رولينج": "window_ops.online.BaseOnlineRolling",
    "نافذة_وبس_ونلين_أساس_ونلين_رولينج_حدّث": "window_ops.online.BaseOnlineRolling.update",
    "نافذة_وبس_ونلين_أساس_ونلين_رولينج_فيت_ترانسفورم": "window_ops.online.BaseOnlineRolling.fit_transform",
    "نافذة_وبس_ونلين_أساس_ونلين_سيسونال_رولينج": "window_ops.online.BaseOnlineSeasonalRolling",
    "نافذة_وبس_ونلين_أساس_ونلين_سيسونال_رولينج_حدّث": "window_ops.online.BaseOnlineSeasonalRolling.update",
    "نافذة_وبس_ونلين_أساس_ونلين_سيسونال_رولينج_فيت_ترانسفورم": "window_ops.online.BaseOnlineSeasonalRolling.fit_transform",
    "نافذة_وبس_ونلين_رولينج_أدنى": "window_ops.online.RollingMin",
    "نافذة_وبس_ونلين_رولينج_أقصى": "window_ops.online.RollingMax",
    "نافذة_وبس_ونلين_رولينج_ستد": "window_ops.online.RollingStd",
    "نافذة_وبس_ونلين_رولينج_ستد_حدّث": "window_ops.online.RollingStd.update",
    "نافذة_وبس_ونلين_رولينج_ستد_فيت_ترانسفورم": "window_ops.online.RollingStd.fit_transform",
    "نافذة_وبس_ونلين_رولينج_متوسط": "window_ops.online.RollingMean",
    "نافذة_وبس_ونلين_سيسونال_رولينج_أدنى": "window_ops.online.SeasonalRollingMin",
    "نافذة_وبس_ونلين_سيسونال_رولينج_أقصى": "window_ops.online.SeasonalRollingMax",
    "نافذة_وبس_ونلين_سيسونال_رولينج_ستد": "window_ops.online.SeasonalRollingStd",
    "نافذة_وبس_ونلين_سيسونال_رولينج_متوسط": "window_ops.online.SeasonalRollingMean",
    "نافذة_وبس_ونلين_سيسونال_يكسباندينج_أدنى": "window_ops.online.SeasonalExpandingMin",
    "نافذة_وبس_ونلين_سيسونال_يكسباندينج_أقصى": "window_ops.online.SeasonalExpandingMax",
    "نافذة_وبس_ونلين_سيسونال_يكسباندينج_ستد": "window_ops.online.SeasonalExpandingStd",
    "نافذة_وبس_ونلين_سيسونال_يكسباندينج_متوسط": "window_ops.online.SeasonalExpandingMean",
    "نافذة_وبس_ونلين_شيفت": "window_ops.online.Shift",
    "نافذة_وبس_ونلين_شيفت_حدّث": "window_ops.online.Shift.update",
    "نافذة_وبس_ونلين_شيفت_فيت_ترانسفورم": "window_ops.online.Shift.fit_transform",
    "نافذة_وبس_ونلين_يكسباندينج_أدنى": "window_ops.online.ExpandingMin",
    "نافذة_وبس_ونلين_يكسباندينج_أدنى_حدّث": "window_ops.online.ExpandingMin.update",
    "نافذة_وبس_ونلين_يكسباندينج_أدنى_فيت_ترانسفورم": "window_ops.online.ExpandingMin.fit_transform",
    "نافذة_وبس_ونلين_يكسباندينج_أقصى": "window_ops.online.ExpandingMax",
    "نافذة_وبس_ونلين_يكسباندينج_أقصى_حدّث": "window_ops.online.ExpandingMax.update",
    "نافذة_وبس_ونلين_يكسباندينج_أقصى_فيت_ترانسفورم": "window_ops.online.ExpandingMax.fit_transform",
    "نافذة_وبس_ونلين_يكسباندينج_ستد": "window_ops.online.ExpandingStd",
    "نافذة_وبس_ونلين_يكسباندينج_ستد_حدّث": "window_ops.online.ExpandingStd.update",
    "نافذة_وبس_ونلين_يكسباندينج_ستد_فيت_ترانسفورم": "window_ops.online.ExpandingStd.fit_transform",
    "نافذة_وبس_ونلين_يكسباندينج_متوسط": "window_ops.online.ExpandingMean",
    "نافذة_وبس_ونلين_يكسباندينج_متوسط_حدّث": "window_ops.online.ExpandingMean.update",
    "نافذة_وبس_ونلين_يكسباندينج_متوسط_فيت_ترانسفورم": "window_ops.online.ExpandingMean.fit_transform",
}

WINDOW_OPS_CONSTS = {
}

IMPORT_MODULES = ['window_ops', 'window_ops.online']
IMPORT_CHECK = r"(?<![\w.])(?:window_ops)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WINDOW_OPS_HELP = [
    "# window_ops - مكتبة window_ops للغة APL",
]

_WINDOW_OPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _window_ops_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WINDOW_OPS_CONSTS:
        return WINDOW_OPS_CONSTS[word]
    if word in WINDOW_OPS_FUNCS:
        return WINDOW_OPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WINDOW_OPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WINDOW_OPS_TOKEN.sub(_window_ops_replace, text)
