## characters.rpy - 角色定义

# ========================
# 角色定义 (Character Definitions)
# ========================

# 主角 - 粘杆处特务（内心独白用，斜体显示内心独白）
define player = Character(None, what_italic=True, what_color="#c8b894")

# 主角对话（有名字时）
define agent = Character("你", color="#c8dbbe")

# 乾隆皇帝 - 仅画外音
define qianlong = Character("乾隆", color="#ffd700", what_color="#ffd700")

# 石匠吴东明
define wu = Character("吴东明", color="#8fbc8f", image="wudongming")

# 农夫沈士良
define shen = Character("沈士良", color="#a0926c", image="shenshiliang")

# 闲汉A
define idlerA = Character("闲汉甲", color="#888888")

# 闲汉B
define idlerB = Character("闲汉乙", color="#888888")

# 画外音 / 旁白
define narrator_voice = Character(None, what_italic=True, what_color="#d4c5a9")

# ========================
# 图像定义 (Image Definitions)
# ========================

# 场景背景
image bg deqing = "images/bg_deqing.png"
image bg black = Solid("#000000")

# 角色立绘
image shenshiliang = "images/shen_shiliang.png"
image wudongming = "images/wu_dongming.png"
image player_char = "images/player_char.png"
