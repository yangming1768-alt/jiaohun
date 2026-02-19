################################################################################
## 初始化
################################################################################

init offset = -1


################################################################################
## 样式
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    background None
    hover_background Solid("#2a2a4e")
    padding (6, 6, 6, 6)

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Solid("#d4c5a9")
    right_bar Solid("#3a3a4a")

style vbar:
    xsize gui.bar_size
    top_bar Solid("#3a3a4a")
    bottom_bar Solid("#d4c5a9")

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Solid("#3a3a4a")
    thumb Solid("#888888")

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Solid("#3a3a4a")
    thumb Solid("#888888")

style slider:
    ysize gui.slider_size
    base_bar Solid("#3a3a4a")
    thumb Solid("#d4c5a9")

style vslider:
    xsize gui.slider_size
    base_bar Solid("#3a3a4a")
    thumb Solid("#d4c5a9")


style frame:
    padding gui.frame_borders.padding
    background Solid("#1a1a2eee")


## 通用 GUI 按钮样式
style gui_button is button
style gui_button_text is button_text
style gui_medium_button is gui_button
style gui_medium_button_text is gui_button_text
style gui_prompt is gui_text
style gui_prompt_text is gui_text
style gui_label is label
style gui_label_text is label_text
style gui_frame is frame
style gui_viewport is viewport
style gui_side is side
style gui_vscrollbar is vscrollbar
style gui_slider is slider


################################################################################
## 游戏内屏幕
################################################################################


# ========================
# 主菜单
# ========================

screen main_menu():
    tag menu

    # ---- 全屏背景图 ----
    add "images/main_menu_bg.png" xsize 1920 ysize 1080 fit "cover"

    # ---- 左侧半透明选项栏 ----
    frame:
        xpos 0
        ypos 0
        xsize 420
        ysize 1080
        background Solid("#0a0a14bb")

        vbox:
            spacing 22
            xalign 0.5
            yalign 0.42

            # 游戏标题
            text "{size=52}叫  魂{/size}" xalign 0.5 color "#d4c5a9" font "simhei.ttf"
            text "SOULSTEALERS" xalign 0.5 size 22 color "#888888" font "simhei.ttf"

            null height 30

            # 菜单按钮
            textbutton _("开始游戏") action Start() xalign 0.5 text_size 36 text_color "#aaaaaa" text_hover_color "#ffffff" text_font "simhei.ttf"
            textbutton _("读取存档") action ShowMenu("load") xalign 0.5 text_size 36 text_color "#aaaaaa" text_hover_color "#ffffff" text_font "simhei.ttf"
            textbutton _("设置") action ShowMenu("preferences") xalign 0.5 text_size 36 text_color "#aaaaaa" text_hover_color "#ffffff" text_font "simhei.ttf"
            textbutton _("关于") action ShowMenu("about") xalign 0.5 text_size 36 text_color "#aaaaaa" text_hover_color "#ffffff" text_font "simhei.ttf"
            textbutton _("退出") action Quit(confirm=True) xalign 0.5 text_size 36 text_color "#aaaaaa" text_hover_color "#ffffff" text_font "simhei.ttf"

    # ---- 底部版权信息 ----
    text "基于孔飞力《叫魂》改编  |  Demo v0.1" xalign 0.5 yalign 0.97 size 18 color "#77777799" font "simhei.ttf"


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

        text what id "what" size gui.text_size

    ## SideImage：仅当角色绑定了 image 属性时自动出现（主角独白/说话、NPC对话）
    ## 立绘底部贴着对话框顶部
    add SideImage() xpos 0 ypos (config.screen_height - gui.textbox_height) yanchor 1.0


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Solid("#0a0a14dd")
    padding (0, 10, 20, 10)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize None
    ypos gui.name_ypos
    padding (10, 5, 10, 5)

style say_label:
    color gui.accent_color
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
        spacing 16
        xsize 960

        for i in items:
            # 条件不满足时（action为None）直接隐藏，不显示置灰选项
            if i.action:
                button:
                    action i.action
                    xfill True
                    background Frame(Solid("#1a1a2e"), 4, 4)
                    hover_background Frame(Solid("#2a2a4e"), 4, 4)
                    padding (36, 14, 30, 14)

                    # 左侧装饰竖线
                    has hbox
                    spacing 0

                    add Solid("#d4c5a966", xsize=3) yalign 0.0 ysize 50
                    null width 14

                    text i.caption:
                        style "choice_button_text"
                        yalign 0.5

                    at choice_appear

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
    size 30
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
# 通知栏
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
# 快捷菜单 (Quick Menu)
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
    font "simhei.ttf"

# 默认显示快捷菜单
default quick_menu = True

init python:
    config.overlay_screens.append("quick_menu")

# ---- 修复 centered 语句字体（否则汉字显示为方块）----
style centered_text:
    font "simhei.ttf"
    color "#d4c5a9"
    text_align 0.5
    xalign 0.5
    yalign 0.5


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
                text "[FileCurrentPage()]" size 20 color "#d4c5a9"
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


################################################################################
## 补充标准屏幕（来自 Ren'Py 模板）
################################################################################


## 输入屏幕 ########################################################################
##
## 此屏幕用于显示 renpy.input。prompt 参数用于传递文本提示。

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## 导航屏幕 ########################################################################
##
## 该屏幕包含在标题菜单和游戏菜单中，提供导航到其他菜单及启动游戏的功能。

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("开始游戏") action Start()

        else:

            textbutton _("历史") action ShowMenu("history")

            textbutton _("保存") action ShowMenu("save")

        textbutton _("读取游戏") action ShowMenu("load")

        textbutton _("设置") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("结束回放") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("标题菜单") action MainMenu()

        textbutton _("关于") action ShowMenu("about")

        if renpy.variant("pc"):

            textbutton _("退出") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    background None
    hover_background Solid("#2a2a4e")
    padding (10, 6, 10, 6)

style navigation_button_text:
    size gui.interface_text_size
    color "#aaaaaa"
    hover_color "#ffffff"
    selected_color gui.accent_color
    font "simhei.ttf"

style return_button is navigation_button
style return_button_text is navigation_button_text


## 关于屏幕 ########################################################################
##
## 此屏幕提供有关游戏和 Ren'Py 的制作人员和版权信息。

screen about():

    tag menu

    use game_menu(_("关于"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("版本 [config.version!t]\n")

            if gui.about:
                text "[gui.about!t]\n"

            text _("引擎：{a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## 帮助屏幕 ########################################################################
##
## 提供有关键盘和鼠标映射信息的屏幕。

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("帮助"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("键盘") action SetScreenVariable("device", "keyboard")
                textbutton _("鼠标") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("手柄") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("回车")
        text _("推进对话并激活界面。")

    hbox:
        label _("空格")
        text _("在没有选择的情况下推进对话。")

    hbox:
        label _("方向键")
        text _("导航界面。")

    hbox:
        label _("Esc")
        text _("访问游戏菜单。")

    hbox:
        label _("Ctrl")
        text _("按住时快进对话。")

    hbox:
        label _("Tab")
        text _("切换对话快进。")

    hbox:
        label _("上一页")
        text _("回退至先前的对话。")

    hbox:
        label _("下一页")
        text _("向前至后来的对话。")

    hbox:
        label "H"
        text _("隐藏用户界面。")

    hbox:
        label "S"
        text _("截图。")

    hbox:
        label "V"
        text _("切换辅助{a=https://doc.renpy.cn/zh-CN/self_voicing.html}机器朗读{/a}。")

    hbox:
        label "Shift+A"
        text _("打开无障碍菜单。")


screen mouse_help():

    hbox:
        label _("左键点击")
        text _("推进对话并激活界面。")

    hbox:
        label _("中键点击")
        text _("隐藏用户界面。")

    hbox:
        label _("右键点击")
        text _("访问游戏菜单。")

    hbox:
        label _("鼠标滚轮上")
        text _("回退至先前的对话。")

    hbox:
        label _("鼠标滚轮下")
        text _("向前至后来的对话。")


screen gamepad_help():

    hbox:
        label _("右扳机键\nA/底键")
        text _("推进对话并激活界面。")

    hbox:
        label _("左扳机键\n左肩键")
        text _("回退至先前的对话。")

    hbox:
        label _("右肩键")
        text _("向前至后来的对话。")

    hbox:
        label _("十字键，摇杆")
        text _("导航界面。")

    hbox:
        label _("开始，向导，B/右键")
        text _("访问游戏菜单。")

    hbox:
        label _("Y/顶键")
        text _("隐藏用户界面。")

    textbutton _("校准") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    background None
    hover_background Solid("#2a2a4e")
    xmargin 12
    padding (10, 6, 10, 6)

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0
