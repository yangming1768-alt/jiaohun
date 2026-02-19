## chapter1.rpy - 第一章：暗流 (The Undercurrent)
## 场景A：德清·东水门 (Deqing East Water Gate)
## 预估时长：4-5分钟

# ========================
# 第一章热区用图
# ========================

image shen_with_red_paper = "images/shen_with_red_paper.png"
image wu_dongming_full = "images/wu_dongming_full.png"
image idlers_group = "images/idlers_group.png"
image red_paper = "images/red_paper.png"


# ========================
# 第一章热区探索界面（图片版）
# ========================

screen hotspot_exploration_ch1(bg_image, decor_images, hotspots_data, continue_label):
    """
    第一章专用热区探索界面
    - bg_image: 背景图片
    - decor_images: 装饰图层（仅展示，不可点击）
    - hotspots_data: 热区数据列表
    - continue_label: 继续剧情的跳转label
    """

    # 背景
    add bg_image

    # 装饰图层（例如沈士良拿红纸）
    for decor in decor_images:
        $ di_image = decor.get("image", None)
        $ di_x = decor.get("x", 0.5)
        $ di_y = decor.get("y", 0.5)
        $ di_zoom = decor.get("zoom", 1.0)

        if di_image:
            add di_image:
                xalign di_x
                yalign di_y
                zoom di_zoom

    # 热区按钮（图片点击）
    for hotspot in hotspots_data:
        $ hs_x = hotspot.get("x", 0.5)
        $ hs_y = hotspot.get("y", 0.5)
        $ hs_action = hotspot.get("action", None)
        $ hs_clicked = hotspot.get("clicked", False)
        $ hs_image = hotspot.get("image", None)
        $ hs_zoom = hotspot.get("zoom", 1.0)

        if hs_image:
            imagebutton:
                xalign hs_x
                yalign hs_y
                idle Transform(hs_image, zoom=hs_zoom, alpha=(0.6 if hs_clicked else 1.0))
                hover Transform(hs_image, zoom=hs_zoom, alpha=1.0)
                focus_mask True
                action hs_action

    # 底部操作栏
    frame:
        xalign 0.5
        yalign 0.95
        xsize 600
        ysize 100
        background Solid("#1a1a2e99")
        padding (30, 20)

        hbox:
            spacing 50
            xalign 0.5
            yalign 0.5

            textbutton "继续剧情 ▶" action Jump(continue_label) text_size 36 text_color "#d4c5a9"
            textbutton "证物袋 📜" action Show("evidence_list_expanded") text_size 36 text_color "#8fbc8f"

# ========================
# 第一章入口
# ========================

label chapter1:

    # ---- BGM ----
    play music "audio/bgm.wav" loop fadein 1.5

    # ---- 初始化证物袋（清空之前数据）----
    $ evidence_list = []

    # ---- 显示证物袋入口（常驻）----
    show screen evidence_pouch

    # ---- 章节标题卡 ----
    scene bg black with fade
    pause 0.3

    centered "{size=+20}{color=#d4c5a9}第一章{/color}{/size}" with dissolve
    pause 0.5
    centered "{size=+10}{color=#d4c5a9}暗  流{/color}{/size}" with dissolve
    pause 1.5

    # ---- 场景转入：德清东水门 ----
    scene bg deqing with Dissolve(2.0)

    # 环境音（如有音频文件则播放）
    if renpy.loadable("audio/ambient/rain_construction.ogg"):
        play ambient "audio/ambient/rain_construction.ogg" fadein 2.0

    pause 0.5

    # ---- 环境描写 ----
    narrator_voice "春雨连绵。运河水涨，浑浊的河面上漂着断枝和烂菜叶。"

    narrator_voice "巨大的木桩像墓碑一样矗立在河水中。每隔数息，一声沉闷的打桩声便从远处传来——"

    if renpy.loadable("audio/sfx/pile_driving.ogg"):
        play sound "audio/sfx/pile_driving.ogg"

    narrator_voice "{b}咚。{/b}"
    pause 0.3
    narrator_voice "{b}咚。{/b}"
    pause 0.3
    narrator_voice "{b}咚。{/b}"

    pause 0.5

    narrator_voice "你身着行商便服，混迹在围观修桥的百姓之中。"
    narrator_voice "腰间的金牌被层层布帛裹紧，藏在贴身衣物下。"

    player "不要打草惊蛇。在这些恐慌的百姓眼中，任何外乡人都可能是'妖人同党'。"

    pause 0.3

    # ---- 核心事件：发现沈士良 ----

    narrator_voice "人群中，你注意到一个神色鬼祟的农夫。"

    narrator_voice "他五十岁上下，面如枯树皮，眼窝深陷。穿着打满补丁的粗布短褐，脚蹬沾满山泥的草鞋。"
    narrator_voice "那双本该木讷的眼睛里，此刻却闪烁着一种近乎疯狂的期待与恨意。"
    narrator_voice "他的手里紧紧攥着一张红纸，正试图接近工匠头领吴东明。"

    # ---- 解锁沈士良资料卡 ----
    player "这个人……有点古怪。"

    # 自动解锁资料卡（玩家可以稍后在证物袋中查看）
    # 此处不强制显示，避免打断节奏

    player "此人形迹可疑。跟上去。"

    # ---- 窃听 ----
    
    pause 0.3

    narrator_voice "你跟随那农夫来到下风口的木桩后侧，借水声掩护，侧耳倾听。"

    pause 0.5

    # ---- 临时用文字说明角色（无素材时）----
    shen "...大师傅，求您叫此二人的魂去顶桥桩...这一吊钱归您..."

    wu "你疯了！哪有什么叫魂！我还要命呢，快滚！"

    narrator_voice "吴东明大惊失色，猛地推开了沈士良。"

    player "妖术！？"
    player "你的心跳不自觉地加快了。"

    pause 0.3

    # ========================
    # 探索节点 1-1：流言的诞生 (带热区交互)
    # ========================

label choice_1_1:

    narrator_voice "突然——沈士良被推倒在地，手中的红纸飘落。"

    narrator_voice "周围围观的闲汉看到了那张纸，立刻炸了锅。"

    idlerA "看！那老头在找石匠叫魂！"

    idlerB "石匠接了！我看见石匠接了纸条！"

    idlerC "赶紧去报官！石匠会叫魂！"

    wu "不是！没有！那是他自己掉的！"

    narrator_voice "吴东明百口莫辩，脸涨得通红。围观的人群越聚越多，窃窃私语像蚊蝇一样嗡嗡作响。"

    hide wudongming with dissolve

    pause 0.5

    # ---- 进入热区探索场景 ----
    narrator_voice "画面仿佛定格了。只有雨丝在动，你可以细细观察现场的每一个细节。"

    # ---- 初始化热区点击计数 ----
    $ hotspot_click_count = 0
    $ ch1_got_red_paper = False
    $ ch1_unlocked_mason = False

    # 跳转到热区探索label
    jump hotspot_scene_1_1


# ========================
# 热区探索场景 1-1
# ========================

label hotspot_scene_1_1:
    # 若已完成三次点击，直接进入抉择
    if hotspot_click_count >= 3:
        jump hotspot_scene_1_1_end

    # 定义热区数据
    python:
        decor_1_1 = []

        hotspots_1_1 = [
            {
                "x": 0.78,                  # 沈士良靠右
                "y": 0.88,
                "name": "【飘落的红纸】",
                "image": "shen_with_red_paper",
                "zoom": 0.33,
                "action": Jump("hotspot_red_paper"),
                "clicked": False
            },
            {
                "x": 0.22,                  # 吴东明靠左
                "y": 0.88,
                "name": "【石匠吴东明】",
                "image": "wu_dongming_full",
                "zoom": 0.33,
                "action": Jump("hotspot_mason"),
                "clicked": False
            },
            {
                "x": 0.50,                  # 围观人群居中靠下
                "y": 0.93,
                "name": "【围观的闲汉】",
                "image": "idlers_group",
                "zoom": 0.36,
                "action": Jump("hotspot_idlers"),
                "clicked": False
            }
        ]

    # 显示热区探索界面
    call screen hotspot_exploration_ch1("bg deqing", decor_1_1, hotspots_1_1, "hotspot_scene_1_1_end")


# ---- 热区1：飘落的红纸 ----
label hotspot_red_paper:

    # 标记已点击
    $ hotspots_1_1[0]["clicked"] = True
    $ hotspot_click_count += 1    # 点击次数+1
    $ ch1_got_red_paper = True

    # 放大查看红纸
    scene bg black with dissolve
    pause 0.3

    narrator_voice "你俯身捡起了那张飘落的红纸。"

    # 显示红纸特写（图片放大）
    show red_paper:
        xalign 0.5
        yalign 0.5
        zoom 1.05
    with dissolve
    pause 0.5

    narrator_voice "红纸上歪歪扭扭地写着一些字，墨迹未干。"
    narrator_voice "虽然字迹拙劣且有错别字，但显然是两个人的生辰八字。"

    player "沈士良想害的……是两个人。"

    # 添加到证物袋
    $ add_evidence(
        item_id="red_paper",
        name="沈士良的红纸",
        icon="images/red_paper.png",
        desc="写有两人生辰八字的红纸",
        detail="红纸上用拙劣的笔迹写着两行生辰八字。墨迹未干，纸张边缘因潮湿而微微卷曲。\n\n这是沈士良带来的，他试图贿赂石匠用这两个人的八字「叫魂」。",
        monologue="叫魂是底层民众最后能想到的反抗手段了……"
    )

    scene bg deqing with dissolve

    # 检查是否达到3次，自动结束
    if hotspot_click_count >= 3:
        jump hotspot_scene_1_1_end
    else:
        # 返回热区探索
        jump hotspot_scene_1_1


# ---- 热区2：石匠吴东明 ----
label hotspot_mason:

    # 标记已点击
    $ hotspots_1_1[1]["clicked"] = True
    $ hotspot_click_count += 1    # 点击次数+1
    $ ch1_unlocked_mason = True

    # 显示吴东明
    scene bg deqing with dissolve

    narrator_voice "你仔细观察吴东明。他皮肤黝黑，肩膀宽阔，常年握锤的手布满老茧。"
    narrator_voice "眼神原本应该坚定坦荡，但此刻却充满惊恐和疑神疑鬼。"

    player "他不是在害怕妖术……他害怕的是被当作妖党抓走。"

    # 解锁资料卡
    show screen info_card("stone_mason")
    pause

    # 检查是否达到3次，自动结束
    if hotspot_click_count >= 3:
        jump hotspot_scene_1_1_end
    else:
        # 返回热区探索
        jump hotspot_scene_1_1


# ---- 热区3：围观的闲汉 ----
label hotspot_idlers:

    # 标记已点击
    $ hotspots_1_1[2]["clicked"] = True
    $ hotspot_click_count += 1    # 点击次数+1

    scene bg deqing with dissolve

    narrator_voice "你扫视那群围观的闲汉。"
    narrator_voice "他们脸上尽是恐惧和惊奇，但是好像还有一点点兴奋..."
    pause 0.3

    narrator_voice "你听到人群中此起彼伏的低语——"

    idlerA "石匠会妖术！我亲眼看见的！"

    idlerB "快去告诉其他人！"

    idlerC "城门外的石匠会叫魂！"

    pause 0.5

    player "流言……正在这群人的嘴里，从无到有地诞生。"

    # 恐慌+1（目睹流言诞生的震撼）
    $ gs.add_panic(1)

    # 添加记忆线索
    $ add_evidence(
        item_id="rumor_birth",
        name="流言的诞生",
        icon="👁️",
        desc="关于「石匠叫魂」的流言起源",
        detail="你亲眼目睹了流言是如何从无到有诞生的：\n\n沈士良试图贿赂石匠，被拒绝后红纸飘落。围观的闲汉看到红纸，立刻开始添油加醋地传播「石匠会叫魂」的谣言。\n\n事实被完全扭曲了。",
        monologue="这些人……他们本身对妖术恐惧，他们也同时在肆意地传播恐惧。"
    )

    # 检查是否达到3次，自动结束
    if hotspot_click_count >= 3:
        jump hotspot_scene_1_1_end
    else:
        # 返回热区探索
        jump hotspot_scene_1_1


# ---- 热区探索结束，进入抉择 ----
label hotspot_scene_1_1_end:

    # 隐藏热区界面，恢复正常剧情
    scene bg deqing with dissolve
    pause 0.5

    player "流言正在成形。我该怎么做？"

    # ---- 关键抉择 1-1 ----

    menu:
        "流言正在从无到有地诞生。你的选择是——"

        "【暗中观察】不干涉":
            jump choice_1_1_A

        "【拾起红纸】质问沈士良，追查真相" if ch1_got_red_paper:
            jump choice_1_1_B

        "【恐吓石匠】凑近吴东明，低声威胁" if ch1_unlocked_mason:
            jump choice_1_1_C


# ========================
# 选项A：暗中观察（冷漠特务）
# ========================

label choice_1_1_A:

    $ gs.log_choice("ch1", "1-1", "A")

    player "……不急。看看这流言如何从一粒火星烧成大火。"

    narrator_voice "你退后一步，背靠墙壁，冷眼旁观。"
    narrator_voice "闲汉们又吵嚷了一阵，终于散去。"
    narrator_voice "他们的脸上大多都蒙上了一层恐惧和不安，但也有一些人显得兴奋和猎奇。"

    idlerA "走走走，去码头那边说——石匠会叫魂！城门外的石匠会叫魂！"

    narrator_voice "关于'石匠叫魂'的流言，就这样开始了。"

    # 理性+1，恐慌+1
    $ gs.add_rationality(1)
    $ gs.add_panic(1)

    # ---- 特殊效果：听觉污染 ----
    pause 0.3

    narrator_voice "你的耳边立刻冒出三条重叠的低语——"

    centered "{i}{color=#993333}石匠害人……{/color}{/i}" with dissolve
    pause 0.2
    centered "{i}{color=#993333}名字不能写……{/color}{/i}" with dissolve
    pause 0.2
    centered "{i}{color=#993333}你也逃不掉……{/color}{/i}" with dissolve
    pause 0.5

    narrator_voice "你摇了摇头。是风声……应该是风声。"

    # 标记：后续流言气泡持续出现
    $ gs.rumor_active = True

    jump chapter1_end


# ========================
# 选项B：质问沈士良（理性路线）
# ========================

label choice_1_1_B:

    $ gs.log_choice("ch1", "1-1", "B")

    narrator_voice "你快步上前，在红纸落地之前弯腰捡起。"
    narrator_voice "趁着混乱，你一把攥住沈士良的胳膊，把他拖到了桥墩下的阴影里。"

    agent "老丈，这生辰八字——写得不对啊。"

    narrator_voice "沈士良浑身一颤，抬头看你。他的眼神从惊恐变成了绝望，然后——崩溃了。"

    shen "官人……你不晓得……我那两个侄子不是人啊……"

    shen "分了我的田，占了我的屋，我去告状，他们就打我。打断了三根肋骨……"

    shen "我听人说，石匠能叫魂……我想……我只是想……"

    narrator_voice "他说不下去了。一个五十岁的老人蹲在泥水里，像个孩子一样抽泣。"

    $ add_evidence(
        item_id="shen_truth",
        name="沈士良的真相",
        icon="💔",
        desc="被侄子虐待的农夫的绝望",
        detail="沈士良并非妖人，他是一个走投无路的受害者。\n\n侄子夺走了他的田产和房屋，他去告状反被打断三根肋骨。在绝望中，他听信了「叫魂」的流言，试图用这种方式报复。\n\n这揭示了妖术恐慌背后的真相：底层社会的互害与无路可走的绝望。",
        monologue="流言不是凭空产生的……它生长在这片绝望的土壤上。"
    )

    # 理性+2
    $ gs.add_rationality(2)

    # ---- 特殊效果：耳根清净 ----
    pause 0.3

    narrator_voice "周围的嘈杂声瞬间变小，背景音变得清晰冷冽。"
    narrator_voice "你听不到任何流言。只有沈士良沉重的呼吸声——和残酷的现实。"

    shen "官人，你能帮我吗？我那两个侄子不是人……"

    narrator_voice "你没有回答。红纸在你手中被雨水浸透，字迹开始模糊。"

    # 恐慌+1（人性之恶的震撼）
    $ gs.add_panic(1)

    hide shenshiliang with dissolve

    jump chapter1_end


# ========================
# 选项C：恐吓吴东明（制造恐惧）
# ========================

label choice_1_1_C:

    $ gs.log_choice("ch1", "1-1", "C")

    narrator_voice "你趁着混乱挤到吴东明身边，压低声音。"

    agent "我见过你半夜把字符……"

    narrator_voice "你还没说完。"

    wu "我不是妖人！！！"

    narrator_voice "吴东明惊恐万分，大喊着猛地后退，撞翻了旁边的木桶——"

    if renpy.loadable("audio/sfx/barrel_crash.ogg"):
        play sound "audio/sfx/barrel_crash.ogg"

    narrator_voice "{b}哗啦——{/b}水洒了一地。"

    narrator_voice "周围的人看到这一幕，脸上的表情变了。"

    idlerA "看！石匠心虚了！他真的会妖术！"

    idlerB "快跑！别让他叫了你的名字！"

    narrator_voice "人群开始四散奔逃，有人跌倒，有人尖叫。恐惧像瘟疫一样瞬间传染开来。"

    # 理性+0，恐慌+2
    $ gs.add_panic(2)

    # ---- 特殊效果：视觉污染 ----
    pause 0.5

    narrator_voice "吴东明逃跑时回头看了你一眼。那惊恐的眼神定格在你的视网膜上。"

    pause 0.3

    narrator_voice "你再次看向河边的木桩——"

    scene bg deqing with dissolve
    pause 0.5

    narrator_voice "恍惚间，你看到吴东明似乎正在把你的画像和写着生辰八字的纸贴在桩头，举起了铁锤——"

    pause 0.8

    narrator_voice "你猛地眨眼。"

    pause 0.3
# ---- 隐藏证物袋 ----
    hide screen evidence_pouch

    
    narrator_voice "……什么都没有。只有光秃秃的木桩，和淅淅沥沥的雨。"

    player "……是我的幻觉。一定是。"

    jump chapter1_end


# ========================
# 第一章结算
# ========================

label chapter1_end:

    scene bg black with Dissolve(2.0)

    pause 0.5

    # 停止环境音
    if renpy.loadable("audio/ambient/rain_construction.ogg"):
        stop ambient fadeout 2.0

    # ---- 结算独白 ----
    centered "{i}{color=#d4c5a9}{size=+2}当我还在回味今天的所见所闻时，{/size}{/color}{/i}" with dissolve
    pause 1.0
    centered "{i}{color=#d4c5a9}{size=+2}关于『石匠叫魂』的流言，{/size}{/color}{/i}" with dissolve
    pause 1.0
    centered "{i}{color=#d4c5a9}{size=+2}已经顺着运河，飘向了下一个码头。{/size}{/color}{/i}" with dissolve
    pause 2.0

    # ---- 显示章节数值摘要 ----
    call screen chapter_summary

    # 进入第二章（尚未实现，显示提示）
    scene bg black with fade
    centered "{size=+5}{color=#d4c5a9}第一章·完{/color}{/size}" with dissolve
    pause 1.0
    centered "{size=-2}{color=#888888}第二章「狂热」正在开发中……{/color}{/size}" with dissolve
    pause 2.0

    return


# ========================
# 章节结算屏幕
# ========================

screen chapter_summary():
    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000                        # 手机横屏增大结算框 (900→1000)
        ysize 550                         # 增加高度 (500→550)
        background Solid("#1a1a2ecc")
        padding (50, 50)                  # 增大内边距 (40→50)

        vbox:
            spacing 25                    # 增大间距 (20→25)
            xalign 0.5

            text "第一章·暗流" xalign 0.5 size 40 color "#d4c5a9"  # 手机增大标题 (32→40)

            null height 15

            hbox:
                spacing 60                # 增大数值间距 (40→60)
                xalign 0.5

                vbox:
                    spacing 10            # 增大间距 (8→10)
                    text "理　性" size 26 color "#8fbc8f" xalign 0.5  # 增大标签 (20→26)
                    text "[gs.rationality]" size 48 color "#8fbc8f" xalign 0.5 bold True  # 增大数字 (36→48)

                vbox:
                    spacing 10
                    text "恐　慌" size 26 color "#cc3333" xalign 0.5  # 增大标签 (20→26)
                    text "[gs.panic]" size 48 color "#cc3333" xalign 0.5 bold True  # 增大数字 (36→48)

            null height 15

            text "心理状态：[gs.get_panic_stage()]" xalign 0.5 size 24 color "#aaaaaa"  # 增大状态文字 (18→24)

            null height 25

            textbutton "继续" action Return() xalign 0.5 text_size 32 text_color "#d4c5a9"  # 增大按钮文字 (22→32)
