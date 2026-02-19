## prologue.rpy - 序章

# 宫门外侍卫
define guard = Character("侍卫", color="#888888")

label prologue:

    scene bg black
    with fade

    stop music

    voice "audio/prologue_1.wav"
    guard "海兰大人，您可以进去了。"

    voice "audio/prologue_2.wav"
    agent "奴才见过主子——{i}（砰砰砰，磕头声）{/i}"

    voice "audio/prologue_3.wav"
    qianlong "朕闻江南有剪辫妖党蛊惑于民。"

    voice "audio/prologue_4.wav"
    qianlong "此等荒唐之事，地方官竟束手无策。"

    voice "audio/prologue_5.wav"
    qianlong "尔受朕之命，即刻南下，查明原委。"

    voice "audio/prologue_6.wav"
    agent "嗻。"

    scene bg black
    with fade

    jump chapter1
