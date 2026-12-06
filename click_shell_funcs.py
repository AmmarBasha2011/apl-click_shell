"""مولّد تلقائياً — مكتبة click_shell لـ APL.

مكتبة click_shell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية click_shell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLICK_SHELL_FUNCS = {
    "كليك_شيل_ديكوراتورس_شيل": "click_shell.decorators.shell",
    "كليك_شيل_كور_جلب_كومبليت": "click_shell.core.get_complete",
    "كليك_شيل_كور_جلب_هيلب": "click_shell.core.get_help",
    "كليك_شيل_كور_جلب_ينفوك": "click_shell.core.get_invoke",
    "كليك_شيل_كور_شيل": "click_shell.core.Shell",
    "كليك_شيل_كور_شيل_أضف_كوماند": "click_shell.core.Shell.add_command",
    "كليك_شيل_كور_شيل_ينفوك": "click_shell.core.Shell.invoke",
    "كليك_شيل_كور_كليك_شيل": "click_shell.core.ClickShell",
    "كليك_شيل_كور_كليك_شيل_أضف_كوماند": "click_shell.core.ClickShell.add_command",
    "كليك_شيل_كور_ماك_كليك_شيل": "click_shell.core.make_click_shell",
}

CLICK_SHELL_CONSTS = {
}

IMPORT_MODULES = ['click_shell', 'click_shell.core', 'click_shell.decorators']
IMPORT_CHECK = r"(?<![\w.])(?:click_shell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLICK_SHELL_HELP = [
    "# click_shell - مكتبة click_shell للغة APL",
]

_CLICK_SHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _click_shell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLICK_SHELL_CONSTS:
        return CLICK_SHELL_CONSTS[word]
    if word in CLICK_SHELL_FUNCS:
        return CLICK_SHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLICK_SHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLICK_SHELL_TOKEN.sub(_click_shell_replace, text)
