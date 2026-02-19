## 此文件包含有可自定义您游戏的设置。


## 基础 ##########################################################################

## 用户可读的游戏名称。此命令用来设置默认窗口标题，并且会在界面和错误报告中出现。

define config.name = _("叫魂 Soulstealers")


## 决定上面给出的标题是否显示在标题界面屏幕。设置为 False 来隐藏标题。

define gui.show_name = True


## 游戏版本号。

define config.version = "0.1.0"


## 放置在游戏内"关于"屏幕上的文本。

define gui.about = _p("""
基于孔飞力《叫魂：1768年中国妖术大恐慌》改编的文字冒险游戏。

推理为骨架 + 心理恐怖为血肉 + 政治抉择驱动结局。

时间：1768年（乾隆三十三年），春季。
地点：江南地区——德清县至萧山县。
""")


## 在构建的发布版中，可执行文件和目录所使用的短名称。此处仅限使用 ASCII 字符，并
## 且不能包含空格、冒号或分号。

define build.name = "Soulstealers"


## 音效和音乐 #######################################################################

define config.has_sound = True
define config.has_music = True
define config.has_voice = True

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"

define config.main_menu_music = "audio/bgm.wav"


## 转场 ##########################################################################

## 进入或退出游戏菜单。
define config.enter_transition = dissolve
define config.exit_transition = dissolve

## 各个游戏菜单之间的转场。
define config.intra_transition = dissolve

## 载入游戏后使用的转场。
define config.after_load_transition = dissolve

## 在游戏结束之后进入主菜单时使用的转场。
define config.end_game_transition = dissolve


## 窗口管理 ########################################################################

define config.window = "auto"

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## 默认设置 ########################################################################

## 控制默认的文字显示速度。（每秒30字符）
default preferences.text_cps = 30

## 默认的自动前进延迟。
default preferences.afm_time = 15


## 存档目录 ########################################################################

define config.save_directory = "Soulstealers-1768"

## 图标
# define config.window_icon = "gui/window_icon.png"


## 移动端适配 #######################################################################

## 启用 OpenGL 2 渲染器
define config.gl2 = True

## 自动存档
define config.has_autosave = True
define config.autosave_on_choice = True


## 构建配置 ########################################################################

init python:

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    build.documentation('*.html')
    build.documentation('*.txt')

# define build.itch_project = "user/soulstealers"
