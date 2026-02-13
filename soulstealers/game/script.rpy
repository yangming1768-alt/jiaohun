## script.rpy - 主入口 + 序章：御命 (The Imperial Order)

# ========================
# 游戏初始化
# ========================

label start:
    # 初始化游戏状态
    $ gs = GameState()

    # ========================
    # 序章：御命 (The Imperial Order)
    # 纯黑屏 + 听觉构建场景，强化皇权的不可直视与压迫感
    # ========================

    # 隐藏所有UI，纯沉浸
    $ renpy.block_rollback()
    $ _game_menu_screen = None
    window hide
    $ _dismiss_pause = False

    scene bg black
    with None

    # 播放序章视频（含画面与音轨）
    # 若 mp4 音轨在某些设备上无法解码，可放置 audio/prologue.ogg 作为兜底音频。
    $ prologue_video = None
    if renpy.loadable("video/prologue.mp4"):
        $ prologue_video = "video/prologue.mp4"
    elif renpy.loadable("video/序章视频.mp4"):
        $ prologue_video = "video/序章视频.mp4"

    if prologue_video is not None:
        if renpy.loadable("audio/prologue.ogg"):
            play music "audio/prologue.ogg" noloop

        $ renpy.movie_cutscene(prologue_video)

        if renpy.music.get_playing(channel="music") == "audio/prologue.ogg":
            stop music fadeout 0.5

    # —— 寂静 ——
    pause 2.0

    # —— 磕头 ——
    centered "{color=#d4c5a9}{size=+5}奴才，见过主子。{/size}{/color}"
    pause 1.5

    scene bg black
    with None

    centered "{b}{color=#d4c5a9}{size=+15}咚！{/size}{/color}{/b}"
    pause 0.6
    centered "{b}{color=#d4c5a9}{size=+15}咚！{/size}{/color}{/b}"
    pause 0.6
    centered "{b}{color=#d4c5a9}{size=+15}咚！{/size}{/color}{/b}"
    pause 1.0

    # —— 乾隆谕旨 ——
    centered "{color=#ffd700}{size=+2}朕闻江南有剪辫妖党，蛊惑愚民。{/size}{/color}"
    pause 2.5

    centered "{color=#ffd700}{size=+2}此等荒唐之事，地方官竟束手无策。{/size}{/color}"
    pause 2.5

    centered "{color=#ffd700}{size=+2}尔受朕之命，即刻南下，查明原委。{/size}{/color}"
    pause 2.5

    # —— 领命 ——
    centered "{color=#d4c5a9}{size=+8}嗻。{/size}{/color}"
    pause 1.5

    # 骤停，切入第一章
    stop music fadeout 0.5

    scene bg black
    with None
    pause 0.5

    # 恢复UI和交互
    $ _dismiss_pause = True
    $ _game_menu_screen = "save"

    # 进入第一章
    jump chapter1
