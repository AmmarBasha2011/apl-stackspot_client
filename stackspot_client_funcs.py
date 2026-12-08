"""مولّد تلقائياً — مكتبة stackspot_client لـ APL.

مكتبة stackspot_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stackspot_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STACKSPOT_CLIENT_FUNCS = {
    "ستاكسبوت_كلينت_كلينت_API_خطأ": "stackspot_client.client.APIError",
    "ستاكسبوت_كلينت_كلينت_اوثينتيكاتيون_خطأ": "stackspot_client.client.AuthenticationError",
    "ستاكسبوت_كلينت_كلينت_ستاك_سبوت_إعداد": "stackspot_client.client.StackSpotConfig",
    "ستاكسبوت_كلينت_كلينت_ستاك_سبوت_إعداد_فروم_ينف": "stackspot_client.client.StackSpotConfig.from_env",
    "ستاكسبوت_كلينت_كلينت_ستاك_سبوت_خطأ": "stackspot_client.client.StackSpotError",
    "ستاكسبوت_كلينت_كلينت_ستاك_سبوت_كلينت": "stackspot_client.client.StackSpotClient",
    "ستاكسبوت_كلينت_كلينت_ستاك_سبوت_كلينت_اوثينتيكات": "stackspot_client.client.StackSpotClient.authenticate",
    "ستاكسبوت_كلينت_كلينت_فاليداتيون_خطأ": "stackspot_client.client.ValidationError",
    "ستاكسبوت_كلينت_كويك_كوماندس_كويك_كوماندس": "stackspot_client.quick_commands.QuickCommands",
    "ستاكسبوت_كلينت_كويك_كوماندس_كويك_كوماندس_جلب_يكسيكوتيون_نتيجة": "stackspot_client.quick_commands.QuickCommands.get_execution_result",
    "ستاكسبوت_كلينت_كويك_كوماندس_كويك_كوماندس_يكسيكوت_كوماند": "stackspot_client.quick_commands.QuickCommands.execute_command",
}

STACKSPOT_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['stackspot_client', 'stackspot_client.client', 'stackspot_client.quick_commands']
IMPORT_CHECK = r"(?<![\w.])(?:stackspot_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STACKSPOT_CLIENT_HELP = [
    "# stackspot_client - مكتبة stackspot_client للغة APL",
]

_STACKSPOT_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stackspot_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STACKSPOT_CLIENT_CONSTS:
        return STACKSPOT_CLIENT_CONSTS[word]
    if word in STACKSPOT_CLIENT_FUNCS:
        return STACKSPOT_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STACKSPOT_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STACKSPOT_CLIENT_TOKEN.sub(_stackspot_client_replace, text)
