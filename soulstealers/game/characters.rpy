## characters.rpy - 角色定义

# ========================
# 角色定义 (Character Definitions)
# ========================

# 主角 - 粘杆处特务（内心独白用，斜体显示内心独白）
define player = Character(None, what_italic=True, what_color="#c8b894", image="player_char")

# 主角对话（有名字时）
define agent = Character("你", color="#c8dbbe", image="player_char")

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

# 闲汉C
define idlerC = Character("闲汉丙", color="#888888")

# 画外音 / 旁白（不显示角色像）
define narrator_voice = Character(None, what_italic=True, what_color="#d4c5a9")

# ========================
# 图像定义 (Image Definitions)
# ========================

# 场景背景（手机横屏 1920x1080 优化）
# 使用 xysize 强制缩放到屏幕尺寸，fit="cover" 确保填满无黑边
image bg deqing = im.Scale("images/bg_deqing.png", 1920, 1080)
image bg black = Solid("#000000")

# 角色立绘（1728x2304 → 缩放为全身像，高度约为屏幕80%）
# 用于 show 语句在场景中央展示
image shenshiliang = Transform("images/shen_shiliang.png", zoom=0.65)
image wudongming = Transform("images/wu_dongming.png", zoom=0.65)
image player_char = Transform("images/player_char.png", zoom=0.65)

# 对话框左侧半身像（裁切上半身，紧贴对话框左边）
# 缩小30%后约350像素宽，对话框高度280匹配
image side player_char = Transform("images/player_char.png", crop=(100, 0, 1450, 1850), zoom=0.38)
image side shenshiliang = Transform("images/shen_shiliang.png", crop=(100, 0, 1450, 1850), zoom=0.38)
image side wudongming = Transform("images/wu_dongming.png", crop=(100, 0, 1450, 1850), zoom=0.38)

# ========================
# 横屏手机适配 Transform（1920x1080）
# 从全身立绘截取上半身，优化显示效果
# ========================

# 单人居中（截取上半身，放大显示）
transform char_center:
    crop (200, 0, 1328, 1400)  # 从全身图截取上半身区域
    zoom 0.55                   # 缩放至适合横屏高度
    xalign 0.5                  # 水平居中
    yalign 0.88                 # 底部对齐，略留空间给对话框

# 双人对话：左侧角色
transform char_left:
    crop (200, 0, 1328, 1400)  # 截取上半身
    zoom 0.50                   # 双人时稍小，避免拥挤
    xalign 0.22                 # 左侧位置
    yalign 0.88

# 双人对话：右侧角色
transform char_right:
    crop (200, 0, 1328, 1400)  # 截取上半身
    zoom 0.50                   # 与左侧保持一致
    xalign 0.78                 # 右侧位置
    yalign 0.88
