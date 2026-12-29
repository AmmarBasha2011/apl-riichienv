Last updated: 2026-12-20

# مكتبة riichienv للغة APL

مكتبة riichienv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `riichienv`.

## التثبيت

```
عمار مكتبة تحميل riichienv
```

أو من داخل مشروعك:

```apl
استورد riichienv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `riichienv`، فلازم تكون متسطبة:

```
pip install riichienv
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 52، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريتشي_إنف_اجينتس_عشوائي_اجينت_عشوائي_اجينت` | `riichienv.agents.random_agent.RandomAgent` | دالة |
| `ريتشي_إنف_اجينتس_عشوائي_اجينت_عشوائي_اجينت_اكت` | `riichienv.agents.random_agent.RandomAgent.act` | دالة |
| `ريتشي_إنف_جام_موديس_تونبو_جام_نمط` | `riichienv.game_modes.TonpuuGameMode` | دالة |
| `ريتشي_إنف_جام_موديس_جام_نمط` | `riichienv.game_modes.GameMode` | دالة |
| `ريتشي_إنف_جام_موديس_جام_نمط_جلب_التالي_كيوكو_بارامس` | `riichienv.game_modes.GameMode.get_next_kyoku_params` | دالة |
| `ريتشي_إنف_جام_موديس_جام_نمط_هل_توبي` | `riichienv.game_modes.GameMode.is_tobi` | دالة |
| `ريتشي_إنف_جام_موديس_جام_نمط_هل_جام_وفير` | `riichienv.game_modes.GameMode.is_game_over` | دالة |
| `ريتشي_إنف_جام_موديس_جلب_جام_نمط` | `riichienv.game_modes.get_game_mode` | دالة |
| `ريتشي_إنف_جام_موديس_ستاندارد_جام_نمط` | `riichienv.game_modes.StandardGameMode` | دالة |
| `ريتشي_إنف_جام_موديس_ستاندارد_جام_نمط_هل_جام_وفير` | `riichienv.game_modes.StandardGameMode.is_game_over` | دالة |
| `ريتشي_إنف_جام_موديس_سودين_ديث_يكيوكو_جام_نمط` | `riichienv.game_modes.SuddenDeathIkkyokuGameMode` | دالة |
| `ريتشي_إنف_جام_موديس_سودين_ديث_يكيوكو_جام_نمط_هل_جام_وفير` | `riichienv.game_modes.SuddenDeathIkkyokuGameMode.is_game_over` | دالة |
| `ريتشي_إنف_جام_موديس_هانتشان_جام_نمط` | `riichienv.game_modes.HanchanGameMode` | دالة |
| `ريتشي_إنف_جام_موديس_واحد_كيوكو_جام_نمط` | `riichienv.game_modes.OneKyokuGameMode` | دالة |
| `ريتشي_إنف_جام_موديس_واحد_كيوكو_جام_نمط_هل_جام_وفير` | `riichienv.game_modes.OneKyokuGameMode.is_game_over` | دالة |
| `ريتشي_إنف_جام_نمط_جام_نوع` | `riichienv.game_mode.GameType` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير` | `riichienv.visualizer.viewer.GameViewer` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_جلب_ريسولتس` | `riichienv.visualizer.viewer.GameViewer.get_results` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_سوماري` | `riichienv.visualizer.viewer.GameViewer.summary` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_شو` | `riichienv.visualizer.viewer.GameViewer.show` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_فروم_جسونل` | `riichienv.visualizer.viewer.GameViewer.from_jsonl` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_فروم_قائمة` | `riichienv.visualizer.viewer.GameViewer.from_list` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_جام_فيوير_فروم_ينف` | `riichienv.visualizer.viewer.GameViewer.from_env` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_شو_ريبلي` | `riichienv.visualizer.viewer.show_replay` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_ميتاداتا_ينجيكتور` | `riichienv.visualizer.viewer.MetadataInjector` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_ميتاداتا_ينجيكتور_بروسيس` | `riichienv.visualizer.viewer.MetadataInjector.process` | دالة |
| `ريتشي_إنف_فيسواليزير_فيوير_مين` | `riichienv.visualizer.viewer.main` | دالة |
| `ريتشي_إنف_كونفيرت_بيشان_إلى_وال` | `riichienv.convert.paishan_to_wall` | دالة |
| `ريتشي_إنف_كونفيرت_تيد_إلى_مبسز` | `riichienv.convert.tid_to_mpsz` | دالة |
| `ريتشي_إنف_كونفيرت_تيد_إلى_مبسز_قائمة` | `riichienv.convert.tid_to_mpsz_list` | دالة |
| `ريتشي_إنف_كونفيرت_تيد_إلى_مجي` | `riichienv.convert.tid_to_mjai` | دالة |
| `ريتشي_إنف_كونفيرت_تيد_إلى_مجي_قائمة` | `riichienv.convert.tid_to_mjai_list` | دالة |
| `ريتشي_إنف_كونفيرت_مبسز_إلى_تيد` | `riichienv.convert.mpsz_to_tid` | دالة |
| `ريتشي_إنف_كونفيرت_مبسز_إلى_تيد_قائمة` | `riichienv.convert.mpsz_to_tid_list` | دالة |
| `ريتشي_إنف_كونفيرت_مبسز_إلى_مجي` | `riichienv.convert.mpsz_to_mjai` | دالة |
| `ريتشي_إنف_كونفيرت_مبسز_إلى_مجي_قائمة` | `riichienv.convert.mpsz_to_mjai_list` | دالة |
| `ريتشي_إنف_كونفيرت_مجي_إلى_تيد` | `riichienv.convert.mjai_to_tid` | دالة |
| `ريتشي_إنف_كونفيرت_مجي_إلى_تيد_قائمة` | `riichienv.convert.mjai_to_tid_list` | دالة |
| `ريتشي_إنف_كونفيرت_مجي_إلى_مبسز` | `riichienv.convert.mjai_to_mpsz` | دالة |
| `ريتشي_إنف_كونفيرت_مجي_إلى_مبسز_قائمة` | `riichienv.convert.mjai_to_mpsz_list` | دالة |
| `ريتشي_إنف_هاند_كونديتيونس` | `riichienv.hand.Conditions` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور` | `riichienv.hand.HandEvaluator` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_3_P` | `riichienv.hand.HandEvaluator3P` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_3_P_جلب_ويتس` | `riichienv.hand.HandEvaluator3P.get_waits` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_3_P_كالك` | `riichienv.hand.HandEvaluator3P.calc` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_3_P_هل_تينبي` | `riichienv.hand.HandEvaluator3P.is_tenpai` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_إلى_نص` | `riichienv.hand.HandEvaluator.to_text` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_جلب_ويتس` | `riichienv.hand.HandEvaluator.get_waits` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_كالك` | `riichienv.hand.HandEvaluator.calc` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_كالك_فروم_نص` | `riichienv.hand.HandEvaluator.calc_from_text` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_هاند_فروم_نص` | `riichienv.hand.HandEvaluator.hand_from_text` | دالة |
| `ريتشي_إنف_هاند_هاند_يفالواتور_هل_تينبي` | `riichienv.hand.HandEvaluator.is_tenpai` | دالة |
| `ريتشي_إنف_جام_موديس_TYPE_تشيكينج` | `riichienv.game_modes.TYPE_CHECKING` | ثابت |
| `ريتشي_إنف_جام_نمط_جام_نوع_SAN_تونبوسين` | `riichienv.game_mode.GameType.SAN_TONPUSEN` | ثابت |
| `ريتشي_إنف_جام_نمط_جام_نوع_SAN_هانتشان` | `riichienv.game_mode.GameType.SAN_HANCHAN` | ثابت |
| `ريتشي_إنف_جام_نمط_جام_نوع_SAN_يكيوكو` | `riichienv.game_mode.GameType.SAN_IKKYOKU` | ثابت |
| `ريتشي_إنف_جام_نمط_جام_نوع_YON_تونبوسين` | `riichienv.game_mode.GameType.YON_TONPUSEN` | ثابت |
| `ريتشي_إنف_جام_نمط_جام_نوع_YON_هانتشان` | `riichienv.game_mode.GameType.YON_HANCHAN` | ثابت |
| `ريتشي_إنف_جام_نمط_جام_نوع_YON_يكيوكو` | `riichienv.game_mode.GameType.YON_IKKYOKU` | ثابت |
| `ريتشي_إنف_كونستس_N_TILES_3P` | `riichienv.consts.N_TILES_3P` | ثابت |
| `ريتشي_إنف_كونستس_N_TILES_4P` | `riichienv.consts.N_TILES_4P` | ثابت |
| `ريتشي_إنف_كونستس_N_TILE_TYPES_3P` | `riichienv.consts.N_TILE_TYPES_3P` | ثابت |
| `ريتشي_إنف_كونستس_N_TILE_TYPES_4P` | `riichienv.consts.N_TILE_TYPES_4P` | ثابت |
