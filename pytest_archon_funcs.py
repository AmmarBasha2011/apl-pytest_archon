"""مولّد تلقائياً — مكتبة pytest_archon لـ APL.

مكتبة pytest_archon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_archon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ARCHON_FUNCS = {
    "بيتيست_ارتشون_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_archon.plugin.pytest_runtest_makereport",
    "بيتيست_ارتشون_بلوجين_تشيك_فيكستور": "pytest_archon.plugin.check_fixture",
    "بيتيست_ارتشون_بلوجين_فورمات_فيلوريس": "pytest_archon.plugin.format_failures",
    "بيتيست_ارتشون_بلوجين_موديل_فيولاتيون": "pytest_archon.plugin.ModelViolation",
    "بيتيست_ارتشون_رول_ارتشرول": "pytest_archon.rule.archrule",
    "بيتيست_ارتشون_رول_رول": "pytest_archon.rule.Rule",
    "بيتيست_ارتشون_رول_رول_استثناء": "pytest_archon.rule.Rule.exclude",
    "بيتيست_ارتشون_رول_رول_باتيرن": "pytest_archon.rule.RulePattern",
    "بيتيست_ارتشون_رول_رول_باتيرن_طابق": "pytest_archon.rule.RulePattern.match",
    "بيتيست_ارتشون_رول_رول_تارجيتس": "pytest_archon.rule.RuleTargets",
    "بيتيست_ارتشون_رول_رول_تارجيتس_استثناء": "pytest_archon.rule.RuleTargets.exclude",
    "بيتيست_ارتشون_رول_رول_تارجيتس_شاولد": "pytest_archon.rule.RuleTargets.should",
    "بيتيست_ارتشون_رول_رول_تارجيتس_شاولد_نوت_يمبورت": "pytest_archon.rule.RuleTargets.should_not_import",
    "بيتيست_ارتشون_رول_رول_تارجيتس_شاولد_يمبورت": "pytest_archon.rule.RuleTargets.should_import",
    "بيتيست_ارتشون_رول_رول_تارجيتس_طابق": "pytest_archon.rule.RuleTargets.match",
    "بيتيست_ارتشون_رول_رول_تارجيتس_مي_يمبورت": "pytest_archon.rule.RuleTargets.may_import",
    "بيتيست_ارتشون_رول_رول_طابق": "pytest_archon.rule.Rule.match",
    "بيتيست_ارتشون_رول_رول_كونسترينتس": "pytest_archon.rule.RuleConstraints",
    "بيتيست_ارتشون_رول_رول_كونسترينتس_تشيك": "pytest_archon.rule.RuleConstraints.check",
    "بيتيست_ارتشون_رول_رول_كونسترينتس_شاولد": "pytest_archon.rule.RuleConstraints.should",
    "بيتيست_ارتشون_رول_رول_كونسترينتس_شاولد_نوت_يمبورت": "pytest_archon.rule.RuleConstraints.should_not_import",
    "بيتيست_ارتشون_رول_رول_كونسترينتس_شاولد_يمبورت": "pytest_archon.rule.RuleConstraints.should_import",
    "بيتيست_ارتشون_رول_رول_كونسترينتس_مي_يمبورت": "pytest_archon.rule.RuleConstraints.may_import",
    "بيتيست_ارتشون_فيلور_أضف_فيلور": "pytest_archon.failure.add_failure",
    "بيتيست_ارتشون_فيلور_اسحب_فيلوريس": "pytest_archon.failure.pop_failures",
    "بيتيست_ارتشون_فيلور_فيلور": "pytest_archon.failure.Failure",
    "بيتيست_ارتشون_كوليكت_باكاج_دير": "pytest_archon.collect.package_dir",
    "بيتيست_ارتشون_كوليكت_ريسولف_مودول_ور_وبجيكت_حسب_سبيك": "pytest_archon.collect.resolve_module_or_object_by_spec",
    "بيتيست_ارتشون_كوليكت_ريسولف_مودول_ور_وبجيكت_حسب_مسار": "pytest_archon.collect.resolve_module_or_object_by_path",
    "بيتيست_ارتشون_كوليكت_ريسولف_يمبورت_فروم": "pytest_archon.collect.resolve_import_from",
    "بيتيست_ارتشون_كوليكت_ريكورس_يمبورتس": "pytest_archon.collect.recurse_imports",
    "بيتيست_ارتشون_كوليكت_كوليكت_يمبورتس": "pytest_archon.collect.collect_imports",
    "بيتيست_ارتشون_كوليكت_مسار_إلى_مودول": "pytest_archon.collect.path_to_module",
    "بيتيست_ارتشون_كوليكت_نوع_تشيكينج_كلاوس": "pytest_archon.collect.type_checking_clause",
    "بيتيست_ارتشون_كوليكت_والك": "pytest_archon.collect.walk",
    "بيتيست_ارتشون_كوليكت_والك_توبليفيل": "pytest_archon.collect.walk_toplevel",
    "بيتيست_ارتشون_كوليكت_والك_رونتيم": "pytest_archon.collect.walk_runtime",
    "بيتيست_ارتشون_كوليكت_يكستراكت_يمبورتس_است": "pytest_archon.collect.extract_imports_ast",
}

PYTEST_ARCHON_CONSTS = {
}

IMPORT_MODULES = ['pytest_archon', 'pytest_archon.collect', 'pytest_archon.failure', 'pytest_archon.plugin', 'pytest_archon.rule']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_archon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ARCHON_HELP = [
    "# pytest_archon - مكتبة pytest_archon للغة APL",
]

_PYTEST_ARCHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_archon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ARCHON_CONSTS:
        return PYTEST_ARCHON_CONSTS[word]
    if word in PYTEST_ARCHON_FUNCS:
        return PYTEST_ARCHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ARCHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ARCHON_TOKEN.sub(_pytest_archon_replace, text)
