## gui.rpy - 界面视觉配置（水墨恐怖风格）

# ========================
# 字体与颜色
# ========================

define gui.text_font = "simhei.ttf"
define gui.name_text_font = "simhei.ttf"
define gui.interface_text_font = "simhei.ttf"

# 整体色调：水墨青灰
define gui.accent_color = "#d4c5a9"
define gui.idle_color = "#888888"
define gui.idle_small_color = "#aaaaaa"
define gui.hover_color = "#d4c5a9"
define gui.selected_color = "#ffffff"
define gui.insensitive_color = "#55555580"
define gui.muted_color = "#3a3a4a"
define gui.hover_muted_color = "#4a4a6a"

define gui.text_color = "#d4c5a9"
define gui.interface_text_color = "#d4c5a9"

# ========================
# 对话框
# ========================

define gui.textbox_height = 380
define gui.textbox_yalign = 1.0

define gui.name_xpos = 60
define gui.name_ypos = 0
define gui.name_xalign = 0.0
define gui.name_text_size = 32
define gui.name_text_color = "#d4c5a9"

define gui.dialogue_xpos = 60
define gui.dialogue_ypos = 70
define gui.dialogue_width = 960
define gui.dialogue_text_size = 28

# ========================
# 选项按钮
# ========================

define gui.choice_button_width = 900
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(40, 12, 40, 12)
define gui.choice_button_text_font = "simhei.ttf"
define gui.choice_button_text_size = 26
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#aaaaaa"
define gui.choice_button_text_hover_color = "#ffffff"
define gui.choice_button_text_insensitive_color = "#55555580"

# ========================
# NVL 模式（内心独白）
# ========================

define gui.nvl_borders = Borders(0, 15, 0, 30)
define gui.nvl_height = None
define gui.nvl_spacing = 15
define gui.nvl_name_xpos = 60
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 150
define gui.nvl_name_xalign = 0.0
define gui.nvl_text_xpos = 60
define gui.nvl_text_ypos = 12
define gui.nvl_text_width = 960
define gui.nvl_text_xalign = 0.0
define gui.nvl_thought_xpos = 60
define gui.nvl_thought_width = 960
define gui.nvl_thought_xalign = 0.0
define gui.nvl_button_xpos = 60
define gui.nvl_button_xalign = 0.0

# ========================
# 窗口样式
# ========================

define gui.main_menu_background = Solid("#0a0a14")
define gui.game_menu_background = Solid("#0a0a14cc")

# ========================
# 移动端适配
# ========================

define gui.button_text_size = 28
define gui.label_text_size = 32
define gui.notify_text_size = 22

# 槽位相关
define gui.slot_button_width = 414
define gui.slot_button_height = 309
define gui.slot_button_borders = Borders(15, 15, 15, 15)
