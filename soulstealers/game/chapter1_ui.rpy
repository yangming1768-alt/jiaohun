## chapter1_ui.rpy - 第一章交互系统UI组件
## 包含：证物袋、资料卡、热区系统
## 手机横屏优化（1920x1080）

# ========================
# 数据结构定义
# ========================

# 证物袋列表（最多8格）
default evidence_list = []

# 资料卡数据库（字典格式）
default info_cards = {
    "stone_mason": {
        "title": "石匠与妖术",
        "content": "在民间传说中，石匠、泥瓦匠由于掌握建筑的法术，常被视为危险人物。\n\n传说他们会将活人的名字写在纸片上贴在桩头，用大锤敲击，以摄取魂魄来加固地基。\n\n这种迷信被称为「打生桩」或「叫魂」。",
        "color": "#8fbc8f"
    },
    "shen_shiliang": {
        "title": "农夫·沈士良",
        "content": "五十岁上下，德清县贫苦农民。\n\n因长期遭受侄子虐待，田产被夺，告状遭打，肋骨被打断三根。\n\n走投无路之下，听信流言，试图贿赂石匠「叫魂」报复侄子。",
        "color": "#a0926c"
    }
   
}

# 当前查看的物品/资料卡ID
default viewing_item = None


# ========================
# Screen 1: 证物袋系统（横屏手机优化）
# ========================

screen evidence_pouch():
    # 底部常驻卷轴图标
    frame:
        xalign 0.98                         # 靠右显示（手机横屏右手操作区）
        yalign 0.95                         # 底部悬浮
        xsize 120                           # 卷轴图标宽度
        ysize 120                           # 卷轴图标高度
        background Solid("#1a1a2e99")       # 半透明背景
        padding (10, 10)

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 5

            # 卷轴图标（文字替代）
            text "📜" size 50 xalign 0.5

            # 物品数量提示
            text "[len(evidence_list)]/8" size 24 color "#d4c5a9" xalign 0.5

        # 点击展开证物袋
        button:
            xfill True
            yfill True
            background None
            action Show("evidence_list_expanded")


# ========================
# Screen 2: 展开的证物袋列表
# ========================

screen evidence_list_expanded():
    modal True                              # 模态窗口，阻止背景交互

    # 半透明遮罩
    button:
        xfill True
        yfill True
        background Solid("#00000066")
        action Hide("evidence_list_expanded")

    # 证物袋主框架
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1600                          # 横屏宽度利用（手机优化）
        ysize 700                           # 适合横屏高度
        background Solid("#1a1a2ecc")
        padding (60, 60)                    # 大内边距（手机触控友好）

        vbox:
            spacing 30
            xalign 0.5

            # 标题栏
            hbox:
                spacing 40
                xalign 0.5

                text "证  物  袋" size 48 color "#d4c5a9" bold True  # 手机大字号

                textbutton "✖" action Hide("evidence_list_expanded") text_size 42 text_color "#cc3333"

            null height 20

            # 物品网格（横向滚动）
            viewport:
                xsize 1480
                ysize 450
                scrollbars "horizontal"
                mousewheel True

                hbox:
                    spacing 35              # 物品间距（防误触）

                    # 遍历证物列表
                    for item in evidence_list:
                        vbox:
                            spacing 12
                            xsize 250       # 单个物品格子宽度

                            # 物品图标/文字占位
                            frame:
                                xsize 250
                                ysize 250
                                background Solid("#3a3a4a")
                                padding (20, 20)

                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    spacing 10

                                    # 物品图标（兼容图片路径和emoji）
                                    $ _icon = item.get("icon", "📄")
                                    if _icon.endswith(".png") or _icon.endswith(".jpg") or _icon.endswith(".webp"):
                                        add Transform(_icon, fit="contain", xsize=210, ysize=160) xalign 0.5
                                    else:
                                        text _icon size 80 xalign 0.5

                                    # 物品名称
                                    text item.get("name", "未知物品") size 28 color "#d4c5a9" xalign 0.5 text_align 0.5

                                # 点击查看详情
                                button:
                                    xfill True
                                    yfill True
                                    background None
                                    action [SetVariable("viewing_item", item), Show("evidence_detail")]

                            # 物品简短描述
                            text item.get("desc", "") size 24 color "#aaaaaa" text_align 0.5 xalign 0.5

                    # 空格子占位（未满8个时）
                    for i in range(8 - len(evidence_list)):
                        frame:
                            xsize 250
                            ysize 250
                            background Solid("#2a2a3a")
                            padding (20, 20)

                            text "空" size 40 color "#555555" xalign 0.5 yalign 0.5

            null height 20

            # 提示文字
            text "点击物品查看详情  ·  拖动滚动查看更多" size 26 color "#888888" xalign 0.5


# ========================
# Screen 3: 物品详情查看（细看模式）
# ========================

screen evidence_detail():
    modal True
    
    # 安全检查：如果 viewing_item 为 None，不显示
    if viewing_item:

        # 半透明遮罩
        button:
            xfill True
            yfill True
            background Solid("#00000099")
            action [SetVariable("viewing_item", None), Hide("evidence_detail")]

        # 详情框架
        frame:
            xalign 0.5
            yalign 0.5
            xsize 1200                          # 手机横屏宽度
            ysize 800                           # 手机横屏高度
            background Solid("#0a0a14ee")
            padding (70, 70)                    # 大内边距

            vbox:
                spacing 35
                xalign 0.5

                # 标题栏
                hbox:
                    spacing 40
                    xalign 0.5

                    text viewing_item.get("name", "物品") size 52 color "#d4c5a9" bold True

                    textbutton "✖" action [SetVariable("viewing_item", None), Hide("evidence_detail")] text_size 42 text_color "#cc3333"

                null height 25

                # 物品大图（文字占位）
                frame:
                    xalign 0.5
                    xsize 400
                    ysize 400
                    background Solid("#1a1a2e")
                    padding (30, 30)

                    text viewing_item.get("icon", "📄") size 150 xalign 0.5 yalign 0.5

                null height 25

                # 详细描述
                viewport:
                    xsize 1060
                    ysize 150
                    scrollbars "vertical"

                    text viewing_item.get("detail", "暂无详细信息。") size 32 color "#d4c5a9" text_align 0.5 xalign 0.5 line_spacing 10  # 手机行距优化

                # 主角独白（如果有）
                if viewing_item.get("monologue"):
                    null height 20
                    text "{i}「" + viewing_item.get("monologue", "") + "」{/i}" size 28 color "#c8b894" text_align 0.5 xalign 0.5


# ========================
# Screen 4: 资料卡系统
# ========================

screen info_card(card_id):
    modal True

    # 获取资料卡数据
    $ card_data = info_cards.get(card_id, {"title": "未知", "content": "暂无资料", "color": "#d4c5a9"})

    # 半透明遮罩
    button:
        xfill True
        yfill True
        background Solid("#00000066")
        action Hide("info_card")

    # 资料卡框架
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1100                          # 手机横屏优化
        ysize 750
        background Solid("#1a1a2ecc")
        padding (60, 60)

        vbox:
            spacing 30
            xalign 0.5

            # 标题栏
            hbox:
                spacing 40
                xalign 0.5

                text "📖 " + card_data["title"] size 48 color card_data["color"] bold True

                textbutton "✖" action Hide("info_card") text_size 42 text_color "#cc3333"

            null height 30

            # 分隔线
            frame:
                xsize 980
                ysize 3
                background Solid(card_data["color"] + "66")
                xalign 0.5

            null height 30

            # 内容显示
            viewport:
                xsize 980
                ysize 450
                scrollbars "vertical"

                text card_data["content"] size 36 color "#d4c5a9" text_align 0.0 line_spacing 15  # 手机行距优化

            null height 30

            # 确认按钮
            textbutton "已阅" action Hide("info_card") xalign 0.5 text_size 36 text_color "#d4c5a9"


# ========================
# Screen 5: 热区探索场景（通用模板）
# ========================

screen hotspot_exploration(bg_image, hotspots_data, continue_label):
    """
    通用热区探索界面
    
    参数说明：
    - bg_image: 背景图片路径
    - hotspots_data: 热区数据列表 [{"x": 0.5, "y": 0.5, "name": "红纸", "action": ...}, ...]
    - continue_label: 继续剧情的跳转label
    """
    
    # 显示背景
    add bg_image

    # 热区层（所有可点击区域）
    for hotspot in hotspots_data:
        $ hs_x = hotspot.get("x", 0.5)      # 热区中心X坐标（比例）
        $ hs_y = hotspot.get("y", 0.5)      # 热区中心Y坐标（比例）
        $ hs_name = hotspot.get("name", "未知")
        $ hs_action = hotspot.get("action", None)
        $ hs_clicked = hotspot.get("clicked", False)  # 是否已点击

        # 热区文字按钮（临时替代图片）
        imagebutton:
            xalign hs_x
            yalign hs_y
            idle Transform(Solid("#d4c5a966" if not hs_clicked else "#88888833"), xsize=180, ysize=100)  # 手机触控友好尺寸
            hover Transform(Solid("#d4c5a9cc"), xsize=180, ysize=100)
            action hs_action

            # 热区名称文字
            at transform:
                alpha (0.6 if hs_clicked else 1.0)  # 已点击变半透明

        # 热区名称标签
        text hs_name:
            xalign hs_x
            yalign hs_y
            size 32                         # 手机可读字号
            color ("#888888" if hs_clicked else "#ffffff")
            text_align 0.5
            outlines [(2, "#000000", 0, 0)]  # 文字描边增强可读性

    # 底部操作栏
    frame:
        xalign 0.5
        yalign 0.95
        xsize 600                           # 手机横屏宽度
        ysize 100                           # 手机触控高度
        background Solid("#1a1a2e99")
        padding (30, 20)

        hbox:
            spacing 50
            xalign 0.5
            yalign 0.5

            # 继续剧情按钮
            textbutton "继续剧情 ▶" action Jump(continue_label) text_size 36 text_color "#d4c5a9"

            # 打开证物袋按钮
            textbutton "证物袋 📜" action Show("evidence_list_expanded") text_size 36 text_color "#8fbc8f"


# ========================
# 工具函数：添加物品到证物袋
# ========================

init python:
    def add_evidence(item_id, name, icon, desc, detail, monologue=""):
        """
        添加物品到证物袋
        
        参数：
        - item_id: 物品唯一ID
        - name: 物品名称
        - icon: 物品图标（emoji或文字）
        - desc: 简短描述
        - detail: 详细说明
        - monologue: 主角独白（可选）
        """
        # 检查是否已存在
        for item in evidence_list:
            if item["id"] == item_id:
                return False  # 已存在，不重复添加
        
        # 检查是否已满
        if len(evidence_list) >= 8:
            renpy.notify("证物袋已满")
            return False
        
        # 添加物品
        evidence_list.append({
            "id": item_id,
            "name": name,
            "icon": icon,
            "desc": desc,
            "detail": detail,
            "monologue": monologue
        })
        
        # 提示音效（如果有）
        if renpy.loadable("audio/sfx/item_get.ogg"):
            renpy.sound.play("audio/sfx/item_get.ogg")
        
        renpy.notify("获得物品：" + name)
        return True
    
    
    def has_evidence(item_id):
        """检查是否拥有某个物品"""
        for item in evidence_list:
            if item["id"] == item_id:
                return True
        return False
    
    
    def mark_hotspot_clicked(hotspots_data, index):
        """标记热区为已点击"""
        if 0 <= index < len(hotspots_data):
            hotspots_data[index]["clicked"] = True
