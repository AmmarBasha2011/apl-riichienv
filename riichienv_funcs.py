"""مولّد تلقائياً — مكتبة riichienv لـ APL.

مكتبة riichienv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية riichienv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RIICHIENV_FUNCS = {
    "ريتشي_إنف_اجينتس_عشوائي_اجينت_عشوائي_اجينت": "riichienv.agents.random_agent.RandomAgent",
    "ريتشي_إنف_اجينتس_عشوائي_اجينت_عشوائي_اجينت_اكت": "riichienv.agents.random_agent.RandomAgent.act",
    "ريتشي_إنف_جام_موديس_تونبو_جام_نمط": "riichienv.game_modes.TonpuuGameMode",
    "ريتشي_إنف_جام_موديس_جام_نمط": "riichienv.game_modes.GameMode",
    "ريتشي_إنف_جام_موديس_جام_نمط_جلب_التالي_كيوكو_بارامس": "riichienv.game_modes.GameMode.get_next_kyoku_params",
    "ريتشي_إنف_جام_موديس_جام_نمط_هل_توبي": "riichienv.game_modes.GameMode.is_tobi",
    "ريتشي_إنف_جام_موديس_جام_نمط_هل_جام_وفير": "riichienv.game_modes.GameMode.is_game_over",
    "ريتشي_إنف_جام_موديس_جلب_جام_نمط": "riichienv.game_modes.get_game_mode",
    "ريتشي_إنف_جام_موديس_ستاندارد_جام_نمط": "riichienv.game_modes.StandardGameMode",
    "ريتشي_إنف_جام_موديس_ستاندارد_جام_نمط_هل_جام_وفير": "riichienv.game_modes.StandardGameMode.is_game_over",
    "ريتشي_إنف_جام_موديس_سودين_ديث_يكيوكو_جام_نمط": "riichienv.game_modes.SuddenDeathIkkyokuGameMode",
    "ريتشي_إنف_جام_موديس_سودين_ديث_يكيوكو_جام_نمط_هل_جام_وفير": "riichienv.game_modes.SuddenDeathIkkyokuGameMode.is_game_over",
    "ريتشي_إنف_جام_موديس_هانتشان_جام_نمط": "riichienv.game_modes.HanchanGameMode",
    "ريتشي_إنف_جام_موديس_واحد_كيوكو_جام_نمط": "riichienv.game_modes.OneKyokuGameMode",
    "ريتشي_إنف_جام_موديس_واحد_كيوكو_جام_نمط_هل_جام_وفير": "riichienv.game_modes.OneKyokuGameMode.is_game_over",
    "ريتشي_إنف_جام_نمط_جام_نوع": "riichienv.game_mode.GameType",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير": "riichienv.visualizer.viewer.GameViewer",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_جلب_ريسولتس": "riichienv.visualizer.viewer.GameViewer.get_results",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_سوماري": "riichienv.visualizer.viewer.GameViewer.summary",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_شو": "riichienv.visualizer.viewer.GameViewer.show",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_فروم_جسونل": "riichienv.visualizer.viewer.GameViewer.from_jsonl",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_فروم_قائمة": "riichienv.visualizer.viewer.GameViewer.from_list",
    "ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_فروم_ينف": "riichienv.visualizer.viewer.GameViewer.from_env",
    "ريتشي_إنف_فيسواليزير_فيوير_شو_ريبلي": "riichienv.visualizer.viewer.show_replay",
    "ريتشي_إنف_فيسواليزير_فيوير_ميتاداتا_ينجيكتور": "riichienv.visualizer.viewer.MetadataInjector",
    "ريتشي_إنف_فيسواليزير_فيوير_ميتاداتا_ينجيكتور_بروسيس": "riichienv.visualizer.viewer.MetadataInjector.process",
    "ريتشي_إنف_فيسواليزير_فيوير_مين": "riichienv.visualizer.viewer.main",
    "ريتشي_إنف_كونفيرت_بيشان_إلى_وال": "riichienv.convert.paishan_to_wall",
    "ريتشي_إنف_كونفيرت_تيد_إلى_مبسز": "riichienv.convert.tid_to_mpsz",
    "ريتشي_إنف_كونفيرت_تيد_إلى_مبسز_قائمة": "riichienv.convert.tid_to_mpsz_list",
    "ريتشي_إنف_كونفيرت_تيد_إلى_مجي": "riichienv.convert.tid_to_mjai",
    "ريتشي_إنف_كونفيرت_تيد_إلى_مجي_قائمة": "riichienv.convert.tid_to_mjai_list",
    "ريتشي_إنف_كونفيرت_مبسز_إلى_تيد": "riichienv.convert.mpsz_to_tid",
    "ريتشي_إنف_كونفيرت_مبسز_إلى_تيد_قائمة": "riichienv.convert.mpsz_to_tid_list",
    "ريتشي_إنف_كونفيرت_مبسز_إلى_مجي": "riichienv.convert.mpsz_to_mjai",
    "ريتشي_إنف_كونفيرت_مبسز_إلى_مجي_قائمة": "riichienv.convert.mpsz_to_mjai_list",
    "ريتشي_إنف_كونفيرت_مجي_إلى_تيد": "riichienv.convert.mjai_to_tid",
    "ريتشي_إنف_كونفيرت_مجي_إلى_تيد_قائمة": "riichienv.convert.mjai_to_tid_list",
    "ريتشي_إنف_كونفيرت_مجي_إلى_مبسز": "riichienv.convert.mjai_to_mpsz",
    "ريتشي_إنف_كونفيرت_مجي_إلى_مبسز_قائمة": "riichienv.convert.mjai_to_mpsz_list",
    "ريتشي_إنف_هاند_كونديتيونس": "riichienv.hand.Conditions",
    "ريتشي_إنف_هاند_هاند_يفالواتور": "riichienv.hand.HandEvaluator",
    "ريتشي_إنف_هاند_هاند_يفالواتور_3_P": "riichienv.hand.HandEvaluator3P",
    "ريتشي_إنف_هاند_هاند_يفالواتور_3_P_جلب_ويتس": "riichienv.hand.HandEvaluator3P.get_waits",
    "ريتشي_إنف_هاند_هاند_يفالواتور_3_P_كالك": "riichienv.hand.HandEvaluator3P.calc",
    "ريتشي_إنف_هاند_هاند_يفالواتور_3_P_هل_تينبي": "riichienv.hand.HandEvaluator3P.is_tenpai",
    "ريتشي_إنف_هاند_هاند_يفالواتور_إلى_نص": "riichienv.hand.HandEvaluator.to_text",
    "ريتشي_إنف_هاند_هاند_يفالواتور_جلب_ويتس": "riichienv.hand.HandEvaluator.get_waits",
    "ريتشي_إنف_هاند_هاند_يفالواتور_كالك": "riichienv.hand.HandEvaluator.calc",
    "ريتشي_إنف_هاند_هاند_يفالواتور_كالك_فروم_نص": "riichienv.hand.HandEvaluator.calc_from_text",
    "ريتشي_إنف_هاند_هاند_يفالواتور_هاند_فروم_نص": "riichienv.hand.HandEvaluator.hand_from_text",
    "ريتشي_إنف_هاند_هاند_يفالواتور_هل_تينبي": "riichienv.hand.HandEvaluator.is_tenpai",
}

RIICHIENV_CONSTS = {
    "ريتشي_إنف_جام_موديس_TYPE_تشيكينج": "riichienv.game_modes.TYPE_CHECKING",
    "ريتشي_إنف_جام_نمط_جام_نوع_SAN_تونبوسين": "riichienv.game_mode.GameType.SAN_TONPUSEN",
    "ريتشي_إنف_جام_نمط_جام_نوع_SAN_هانتشان": "riichienv.game_mode.GameType.SAN_HANCHAN",
    "ريتشي_إنف_جام_نمط_جام_نوع_SAN_يكيوكو": "riichienv.game_mode.GameType.SAN_IKKYOKU",
    "ريتشي_إنف_جام_نمط_جام_نوع_YON_تونبوسين": "riichienv.game_mode.GameType.YON_TONPUSEN",
    "ريتشي_إنف_جام_نمط_جام_نوع_YON_هانتشان": "riichienv.game_mode.GameType.YON_HANCHAN",
    "ريتشي_إنف_جام_نمط_جام_نوع_YON_يكيوكو": "riichienv.game_mode.GameType.YON_IKKYOKU",
    "ريتشي_إنف_كونستس_N_TILES_3P": "riichienv.consts.N_TILES_3P",
    "ريتشي_إنف_كونستس_N_TILES_4P": "riichienv.consts.N_TILES_4P",
    "ريتشي_إنف_كونستس_N_TILE_TYPES_3P": "riichienv.consts.N_TILE_TYPES_3P",
    "ريتشي_إنف_كونستس_N_TILE_TYPES_4P": "riichienv.consts.N_TILE_TYPES_4P",
}

IMPORT_MODULES = ['riichienv', 'riichienv.agents.random_agent', 'riichienv.consts', 'riichienv.convert', 'riichienv.game_mode', 'riichienv.game_modes', 'riichienv.hand', 'riichienv.visualizer.viewer']
IMPORT_CHECK = r"(?<![\w.])(?:riichienv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RIICHIENV_HELP = [
    "# riichienv - مكتبة riichienv للغة APL",
]

_RIICHIENV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _riichienv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RIICHIENV_CONSTS:
        return RIICHIENV_CONSTS[word]
    if word in RIICHIENV_FUNCS:
        return RIICHIENV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RIICHIENV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RIICHIENV_TOKEN.sub(_riichienv_replace, text)
