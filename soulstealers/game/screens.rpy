## screens.rpy - 基础界面定义

# ========================
# 主菜单
# ========================

screen main_menu():
    tag menu

    add Solid("#0a0a14")

    frame:
        xalign 0.5
        yalign 0.4
        background None

        vbox:
            spacing 15
            xalign 0.5

            text "{size=+30}叫  魂{/size}" xalign 0.5 color "#d4c5a9"
            text "{size=-4}SOULSTEALERS{/size}" xalign 0.5 color "#888888"

            null height 40

            textbutton _("开始游戏") action Start() xalign 0.5 text_size 28 text_color "#aaaaaa" text_hover_color "#ffffff"
            textbutton _("读取存档") action ShowMenu("load") xalign 0.5 text_size 28 text_color "#aaaaaa" text_hover_color "#ffffff"
            textbutton _("设置") action ShowMenu("preferences") xalign 0.5 text_size 28 text_color "#aaaaaa" text_hover_color "#ffffff"
            textbutton _("退出") action Quit(confirm=True) xalign 0.5 text_size 28 text_color "#aaaaaa" text_hover_color "#ffffff"

    # 底部版权信息
    text "基于孔飞力《叫魂》改编  |  Demo v0.1" xalign 0.5 yalign 0.95 size 14 color "#555555"


# ========================
# 对话框 (Say Screen)
# ========================

screen say(who, what):
    style_prefix "say"

    window:
        id "window"

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who" size gui.name_text_size

        text what id "what" size gui.dialogue_text_size


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Solid("#0a0a14dd")
    padding (30, 20, 30, 20)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize None
    ypos gui.name_ypos
    padding (10, 5, 10, 5)

style say_label:
    color gui.name_text_color
    size gui.name_text_size
    font "simhei.ttf"

style say_dialogue:
    xpos gui.dialogue_xpos
    xanchor 0
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    color "#d4c5a9"
    font "simhei.ttf"


# ========================
# 选择菜单 (Choice Screen)
# ========================

screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        for i in items:
            button:
                action i.action
                xsize 960
                yminimum 70
                background Frame(Solid("#1a1a2e"), 4, 4)
                hover_background Frame(Solid("#2a2a4e"), 4, 4)
                padding (30, 16, 30, 16)
                left_margin 20
                right_margin 20

                hbox:
                    spacing 12
                    yalign 0.5

                    text "▸" yalign 0.0 size 22 color "#d4c5a900"
                    text i.caption:
                        style "choice_button_text"
                        yalign 0.5

                at choice_appear

                # 左侧装饰竖线
                add Solid("#d4c5a966", xsize=3, ysize=1.0) xalign 0.0 yalign 0.5

transform choice_appear:
    on show:
        alpha 0.0 xoffset -20
        easein 0.4 alpha 1.0 xoffset 0
    on idle:
        alpha 1.0

style choice_vbox:
    xalign 0.5
    yalign 0.5

style choice_button_text is default:
    color "#aaaaaa"
    hover_color "#ffffff"
    insensitive_color "#55555580"
    size 24
    font "simhei.ttf"
    text_align 0.0
    layout "subtitle"


# ========================
# NVL模式（内心独白）
# ========================

screen nvl(dialogue, items=None):
    window:
        style "nvl_window"
        background Solid("#0a0a14dd")

        has vbox:
            spacing gui.nvl_spacing

        for d in dialogue:
            window:
                id d.window_id
                style "nvl_dialogue"
                background None
                padding (40, 8)

                vbox:
                    spacing 5
                    if d.who is not None:
                        text d.who size 22 color "#8fbc8f" font "simhei.ttf"

                    text d.what id d.what_id size 24 color "#c8b894" font "simhei.ttf"

        if items:
            vbox:
                for i in items:
                    textbutton i.caption:
                        action i.action
                        style "nvl_button"

    add SideImage() xalign 0 yalign 1.0

style nvl_window:
    xfill True
    yfill True
    padding (30, 30, 30, 30)


# ========================
# 通知框
# ========================

screen notify(message):
    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide("notify")

transform notify_appear:
    on show:
        alpha 0
        linear 0.25 alpha 1.0
    on hide:
        linear 0.5 alpha 0.0

style notify_frame:
    ypos 68
    background Solid("#1a1a2ecc")
    padding (16, 8, 40, 8)
    xalign 0.5

style notify_text:
    color "#d4c5a9"
    size gui.notify_text_size


# ========================
# 快速菜单 (Quick Menu)
# ========================

screen quick_menu():
    zorder 100

    hbox:
        style_prefix "quick"
        xalign 0.5
        yalign 1.0
        yoffset -10

        textbutton _("回退") action Rollback()
        textbutton _("历史") action ShowMenu("history")
        textbutton _("跳过") action Skip() alternate Skip(fast=True, confirm=True)
        textbutton _("自动") action Preference("auto-forward", "toggle")
        textbutton _("保存") action ShowMenu("save")
        textbutton _("设置") action ShowMenu("preferences")

style quick_button:
    padding (10, 6, 10, 6)

style quick_button_text:
    size 16
    color "#888888"
    hover_color "#d4c5a9"
    selected_color "#d4c5a9"

# 默认显示快速菜单
init python:
    config.overlay_screens.append("quick_menu")


# ========================
# 确认对话框 (Confirm / Yes-No)
# ========================

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200

    add Solid("#000000aa")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 600
        ysize 260
        background Solid("#1a1a2eee")
        padding (40, 30)

        vbox:
            spacing 30
            xalign 0.5

            text message xalign 0.5 text_align 0.5 size 24 color "#d4c5a9"

            hbox:
                spacing 80
                xalign 0.5
                textbutton _("确定") action yes_action text_size 22 text_color "#d4c5a9" text_hover_color "#ffffff"
                textbutton _("取消") action no_action text_size 22 text_color "#888888" text_hover_color "#ffffff"


# ========================
# 游戏菜单基础框架
# ========================

screen game_menu(title, scroll=None):
    style_prefix "game_menu"

    add Solid("#0a0a14cc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1200
        ysize 800
        background Solid("#1a1a2eee")
        padding (40, 40)

        vbox:
            spacing 20

            text title size 32 color "#d4c5a9" xalign 0.5

            null height 10

            if scroll == "viewport":
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    ysize 600
                    transclude
            else:
                transclude

    textbutton _("返回") action Return() xalign 0.95 yalign 0.05 text_size 22 text_color "#888888" text_hover_color "#d4c5a9"


# ========================
# 存档界面
# ========================

screen save():
    tag menu
    use file_slots(_("保存"))

screen load():
    tag menu
    use file_slots(_("读取"))

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("{} 页"), auto=_("自动存档"), quick=_("快速存档"))

    use game_menu(title):
        fixed:
            ## 存档槽网格
            grid 3 2:
                xalign 0.5
                yalign 0.3
                spacing 15

                for i in range(1, 7):
                    button:
                        action FileAction(i)
                        xsize 300
                        ysize 180
                        background Solid("#2a2a3e")
                        hover_background Solid("#3a3a5e")
                        padding (10, 10)

                        vbox:
                            spacing 5
                            text FileTime(i, format=_("{#file_time}%Y/%m/%d %H:%M"), empty=_("空槽位")) size 16 color "#aaaaaa"
                            text FileSaveName(i) size 14 color "#888888"

            ## 翻页按钮
            hbox:
                xalign 0.5
                yalign 0.95
                spacing 20
                textbutton _("<") action FilePagePrevious() text_size 20 text_color "#888888" text_hover_color "#d4c5a9"
                text _("{}" ).format(persistent._file_page if persistent._file_page is not None else 1) size 20 color "#d4c5a9"
                textbutton _(">") action FilePageNext() text_size 20 text_color "#888888" text_hover_color "#d4c5a9"


# ========================
# 设置界面
# ========================

screen preferences():
    tag menu

    use game_menu(_("设置")):
        vbox:
            spacing 20

            hbox:
                spacing 20
                text _("文字速度") size 20 color "#d4c5a9" yalign 0.5 xsize 150
                bar value Preference("text speed") xsize 400 yalign 0.5

            hbox:
                spacing 20
                text _("自动前进") size 20 color "#d4c5a9" yalign 0.5 xsize 150
                bar value Preference("auto-forward time") xsize 400 yalign 0.5

            hbox:
                spacing 20
                text _("音乐音量") size 20 color "#d4c5a9" yalign 0.5 xsize 150
                bar value Preference("music volume") xsize 400 yalign 0.5

            hbox:
                spacing 20
                text _("音效音量") size 20 color "#d4c5a9" yalign 0.5 xsize 150
                bar value Preference("sound volume") xsize 400 yalign 0.5

            null height 10

            hbox:
                spacing 30
                text _("全屏模式") size 20 color "#d4c5a9" yalign 0.5 xsize 150
                textbutton _("开") action Preference("display", "fullscreen") text_size 20 text_color "#888888" text_hover_color "#ffffff"
                textbutton _("关") action Preference("display", "window") text_size 20 text_color "#888888" text_hover_color "#ffffff"


# ========================
# 历史记录界面
# ========================

screen history():
    tag menu

    use game_menu(_("历史记录"), scroll="viewport"):
        vbox:
            spacing 15

            for h in _history_list:
                frame:
                    background Solid("#1a1a2e88")
                    padding (20, 10)
                    xfill True

                    vbox:
                        spacing 5
                        if h.who:
                            text h.who size 18 color "#8fbc8f"
                        text h.what size 20 color "#d4c5a9"

            if not _history_list:
                text _("暂无历史记录。") size 20 color "#888888" xalign 0.5


# ========================
# 跳过提示
# ========================

screen skip_indicator():
    zorder 100

    frame:
        xalign 0.0
        yalign 0.0
        background Solid("#1a1a2ecc")
        padding (10, 5)
        text _("正在跳过") size 16 color "#d4c5a9"
