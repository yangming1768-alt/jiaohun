## systems.rpy - 核心数值系统 & 心理恐怖系统

init python:

    # ============================
    # 核心数值系统
    # ============================

    class GameState:
        """管理理性值、恐慌值和NPC关系"""
        def __init__(self):
            self.rationality = 0      # 理性值
            self.panic = 0            # 恐慌值
            self.trust_zhengyi = 0    # 正一信任度
            self.alert_caifu = 0      # 蔡甫警惕度
            self.coop_magistrate = 0  # 县令合作度
            self.choices_log = []     # 记录玩家选择
            self.rumor_active = False  # 流言气泡是否激活

        def add_rationality(self, val):
            self.rationality += val
            self.rationality = max(0, self.rationality)
            renpy.notify("理性 {:+d}".format(val))

        def add_panic(self, val):
            self.panic += val
            self.panic = max(0, self.panic)
            if val > 0:
                renpy.notify("恐慌 {:+d}".format(val))
            # 触发恐慌阶段效果
            self.apply_panic_effects()

        def log_choice(self, chapter, choice_id, option):
            self.choices_log.append({
                "chapter": chapter,
                "choice": choice_id,
                "option": option
            })

        def apply_panic_effects(self):
            """根据恐慌值应用视觉效果"""
            if self.panic >= 5:
                # 癫狂阶段
                renpy.show_screen("panic_overlay", intensity=3)
            elif self.panic >= 3:
                # 惊惧阶段
                renpy.show_screen("panic_overlay", intensity=2)
            elif self.panic >= 1:
                # 疑虑阶段
                renpy.show_screen("panic_overlay", intensity=1)
            else:
                if renpy.get_screen("panic_overlay"):
                    renpy.hide_screen("panic_overlay")

        def get_panic_stage(self):
            if self.panic >= 5:
                return "癫狂"
            elif self.panic >= 3:
                return "惊惧"
            elif self.panic >= 1:
                return "疑虑"
            else:
                return "平静"

# ============================
# 恐慌视觉叠层 (Panic Overlay Screen)
# ============================

screen panic_overlay(intensity=1):
    zorder 100
    if intensity == 1:
        # 疑虑：轻微暗角（纯色模拟）
        add Solid("#00000022")
    elif intensity == 2:
        # 惊惧：暗角加深 + 轻微红色
        add Solid("#1a000044")
    elif intensity >= 3:
        # 癫狂：重度暗角 + 水墨侵蚀
        add Solid("#1a000088")

# ============================
# 恐慌特效变换 (Panic Transforms)
# ============================

# 文字抖动效果（恐慌时选项抖动）
transform choice_shake:
    linear 0.05 xoffset 2
    linear 0.05 xoffset -2
    linear 0.05 xoffset 1
    linear 0.05 xoffset -1
    linear 0.05 xoffset 0
    pause 1.5
    repeat

# 幻觉闪烁效果
transform hallucination_flash:
    alpha 0.0
    linear 0.3 alpha 0.8
    pause 0.5
    linear 0.2 alpha 0.0

# 画面轻微晃动
transform screen_sway:
    linear 2.0 xoffset 3 yoffset 2
    linear 2.0 xoffset -3 yoffset -2
    repeat

# 渐入
transform fadein_slow:
    alpha 0.0
    linear 1.5 alpha 1.0

# 渐出
transform fadeout_slow:
    alpha 1.0
    linear 1.5 alpha 0.0

# ============================
# 流言气泡系统 (Rumor Bubble System)
# ============================

init python:
    import random

    rumor_texts = [
        "石匠害人……",
        "名字不能写……",
        "你也逃不掉……",
        "辫子……小心你的辫子……",
        "听说城西有人丢了魂……",
        "那和尚夜里念咒……",
        "千万别说自己的名字……",
    ]

    def get_random_rumor():
        return random.choice(rumor_texts)

screen rumor_bubble():
    zorder 90
    timer 8.0 action Hide("rumor_bubble") repeat False

    frame:
        xalign 0.5
        yalign 0.1
        background Solid("#1a1a2e88")
        padding (20, 10)
        text get_random_rumor() size 18 color "#aa3333" italic True

# ============================
# 心理恐怖事件 (Horror Events)
# ============================

label horror_whisper:
    # H-1: 背后的低语（恐慌≥2）
    scene bg black with dissolve
    pause 0.5
    if renpy.loadable("audio/sfx/whisper.ogg"):
        play sound "audio/sfx/whisper.ogg"

    centered "{i}{color=#993333}……你的辫子……{/color}{/i}" with dissolve
    pause 1.0
    centered "{i}{color=#993333}……{/color}{/i}"
    pause 0.5

    narrator_voice "你猛然回头——身后只有空荡荡的街道。"
    pause 0.5
    return

label horror_mirror:
    # H-2: 镜中魅影（恐慌≥3）
    narrator_voice "你路过一面铜镜。"
    pause 0.3
    narrator_voice "倒影中，你的辫子……似乎短了一截。"
    pause 0.8
    narrator_voice "你定睛再看——一切正常。"
    pause 0.5
    return
