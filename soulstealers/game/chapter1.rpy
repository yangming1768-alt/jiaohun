## chapter1.rpy - 第一章：暗流 (The Undercurrent)
## 场景A：德清·东水门 (Deqing East Water Gate)
## 预估时长：4-5分钟

# ========================
# 第一章入口
# ========================

label chapter1:

    # ---- 章节标题卡 ----
    scene bg black with fade
    pause 0.3

    centered "{size=+20}{color=#d4c5a9}第一章{/color}{/size}" with dissolve
    pause 0.5
    centered "{size=+10}{color=#d4c5a9}暗  流{/color}{/size}" with dissolve
    pause 0.5
    centered "{size=-2}{color=#888888}The Undercurrent{/color}{/size}" with dissolve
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

    player "切记——此时亮明身份会打草惊蛇。在这些恐慌的百姓眼中，任何外乡人都可能是'妖人同党'。"

    pause 0.3

    # ---- 核心事件：发现沈士良 ----

    narrator_voice "人群中，你注意到一个神色鬼祟的农夫。"

    show shenshiliang at center with dissolve

    narrator_voice "他五十岁上下，面如枯树皮，眼窝深陷。穿着打满补丁的粗布短褐，脚蹬沾满山泥的草鞋。"
    narrator_voice "那双本该木讷的眼睛里，此刻却闪烁着一种近乎疯狂的期待与恨意。"
    narrator_voice "他的手里紧紧攥着一张{color=#cc3333}红纸{/color}，正试图接近工匠头领吴东明。"

    player "此人形迹可疑。跟上去。"

    # ---- 窃听 ----

    hide shenshiliang with dissolve
    pause 0.3

    narrator_voice "你跟随那农夫来到下风口的木桩后侧，借水声掩护，侧耳倾听。"

    pause 0.5

    show shenshiliang at left with dissolve

    shen "...大师傅，求您叫此二人的魂去顶桥桩...这一吊钱归您..."

    show wudongming at right with dissolve

    wu "你疯了！哪有什么叫魂！我还要命呢，快滚！"

    narrator_voice "吴东明大惊失色，猛地推开了沈士良。"

    player "……验证了。不是妖术——是私怨，是一个被欺凌的老人孤注一掷的恶意。"
    player "但听到这种赤裸裸的恨意，心跳还是不自觉地加快了。"

    # 恐慌+1（恶意的普遍性）
    $ gs.add_panic(1)

    pause 0.3

    # ========================
    # 探索节点 1-1：流言的诞生
    # ========================

label choice_1_1:

    narrator_voice "突然——沈士良被推倒在地，手中的{color=#cc3333}红纸{/color}飘落。"

    hide wudongming
    hide shenshiliang
    with dissolve

    narrator_voice "周围围观的闲汉看到了那张纸，立刻炸了锅。"

    idlerA "看！那老头在找石匠叫魂！"

    idlerB "石匠接了！我看见石匠接了纸条！"

    narrator_voice "——完全扭曲了事实。"

    show wudongming at center with dissolve

    wu "不是！没有！那是他自己掉的！"

    narrator_voice "吴东明百口莫辩，脸涨得通红。围观的人群越聚越多，窃窃私语像蚊蝇一样嗡嗡作响。"

    hide wudongming with dissolve

    pause 0.3

    player "流言正在成形。我该怎么做？"

    # ---- 关键抉择 1-1 ----

    menu:
        "流言正在从无到有地诞生。你的选择是——"

        "【暗中观察，记录流言】\n不做干涉，记录流言如何产生。":
            jump choice_1_1_A

        "【拾起红纸，质问沈士良】\n捡起红纸，把沈士良拉到角落追问。":
            jump choice_1_1_B

        "【趁乱恐吓吴东明】\n凑近吴东明低声威胁。":
            jump choice_1_1_C


# ========================
# 选项A：暗中观察（冷漠特务）
# ========================

label choice_1_1_A:

    $ gs.log_choice("ch1", "1-1", "A")

    player "……不急。看看这流言如何从一粒火星烧成大火。"

    narrator_voice "你退后一步，背靠墙壁，冷眼旁观。"
    narrator_voice "闲汉们又吵嚷了一阵，终于散去。但你注意到，他们走时脸上的表情不是恐惧——是兴奋。"
    narrator_voice "好像捡到了什么了不得的谈资。"

    idlerA "走走走，去码头那边说——石匠会叫魂！德清的石匠会叫魂！"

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

    show shenshiliang at center with dissolve

    agent "老丈，这生辰八字——写得不对啊。"

    narrator_voice "沈士良浑身一颤，抬头看你。他的眼神从惊恐变成了绝望，然后——崩溃了。"

    shen "官人……你不晓得……我那两个侄子不是人啊……"

    shen "分了我的田，占了我的屋，我去告状，他们就打我。打断了三根肋骨……"

    shen "我听人说，石匠能叫魂……我想……我只是想……"

    narrator_voice "他说不下去了。一个五十岁的老人蹲在泥水里，像个孩子一样抽泣。"

    player "……这不是妖术，是人吃人。"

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

    show wudongming at center with dissolve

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

    hide wudongming with dissolve

    # ---- 特殊效果：视觉污染 ----
    pause 0.5

    narrator_voice "吴东明逃跑时回头看了你一眼。那惊恐的眼神定格在你的视网膜上。"

    pause 0.3

    narrator_voice "你再次看向河边的木桩——"

    scene bg deqing with dissolve
    pause 0.5

    narrator_voice "恍惚间，你看到吴东明似乎正在把{color=#cc3333}你的画像{/color}贴在桩头，举起了铁锤——"

    pause 0.8

    narrator_voice "你猛地眨眼。"

    pause 0.3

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
    centered "{i}{color=#d4c5a9}{size=+2}当我还在思考那张红纸时，{/size}{/color}{/i}" with dissolve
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
        xsize 900
        ysize 500
        background Solid("#1a1a2ecc")
        padding (40, 40)

        vbox:
            spacing 20
            xalign 0.5

            text "第一章·暗流" xalign 0.5 size 32 color "#d4c5a9"

            null height 10

            hbox:
                spacing 40
                xalign 0.5

                vbox:
                    spacing 8
                    text "理　性" size 20 color "#8fbc8f" xalign 0.5
                    text "[gs.rationality]" size 36 color "#8fbc8f" xalign 0.5 bold True

                vbox:
                    spacing 8
                    text "恐　慌" size 20 color "#cc3333" xalign 0.5
                    text "[gs.panic]" size 36 color "#cc3333" xalign 0.5 bold True

            null height 10

            text "心理状态：[gs.get_panic_stage()]" xalign 0.5 size 18 color "#aaaaaa"

            null height 20

            textbutton "继续" action Return() xalign 0.5 text_size 22 text_color "#d4c5a9"
