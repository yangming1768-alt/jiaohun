## script.rpy - 主入口
# ========================
# 游戏初始化
# ========================

label start:
    # 初始化游戏状态
    $ gs = GameState()

    # 进入序章
    jump prologue
