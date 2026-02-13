## options.rpy - 游戏基本配置

define config.name = _("叫魂 Soulstealers")
define config.version = "0.1.0"

define gui.about = _p("""
基于孔飞力《叫魂：1768年中国妖术大恐慌》改编的文字冒险游戏。

推理为骨架 + 心理恐怖为血肉 + 政治抉择驱动结局。

时间：1768年（乾隆三十三年），春季。
地点：江南地区——德清县至萧山县。
""")

define build.name = "Soulstealers"

## 窗口尺寸 - 竖屏9:16，适配移动端
define config.screen_width = 1080
define config.screen_height = 1920

## 文本速度
default preferences.text_cps = 30

## 自动前进延迟
default preferences.afm_time = 15

## 存档槽数量
define config.has_autosave = True
define config.autosave_on_choice = True

## 过渡效果
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.after_load_transition = dissolve
define config.end_game_transition = dissolve

## 移动端适配
define config.gl2 = True
