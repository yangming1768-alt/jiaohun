# 叫魂 Soulstealers — Copilot 工作区指令

基于孔飞力《叫魂：1768年中国妖术大恐慌》改编的 Ren'Py 文字冒险游戏。

## 构建与运行

> ⚠️ `.rpy` 文件不能用 `python.exe` 直接运行，必须通过 **Ren'Py SDK 8.0+** 启动。

1. 下载并解压 Ren'Py SDK → 打开 `renpy.exe` Launcher
2. 在 Launcher 中将"项目目录"设置为 `jiaohun/`（即 `soulstealers/` 的父目录）
3. 选中 `soulstealers` 项目 → 点击"启动项目"

缓存文件位于 `soulstealers/game/cache/`，由 Ren'Py 自动管理，不要手动编辑 `.rpyc` / `.rpyb` 文件。

## 项目架构

```
soulstealers/game/
├── script.rpy          # 入口：初始化 GameState，跳转 prologue
├── prologue.rpy        # 序章：黑屏任务接受，jump → chapter1
├── chapter1.rpy        # 第一章主体：热区探索 → 三选一分支 → 数值反馈
├── chapter1_ui.rpy     # UI 组件库：证物袋（8格）、资料卡库、热区探索屏幕
├── systems.rpy         # 核心系统：GameState 类、恐慌/理性机制、心理恐怖事件
├── characters.rpy      # 角色定义（12+）、立绘变换、对话框配色
├── screens.rpy         # GUI 基础：样式、字体、颜色、转场统一定义
├── gui.rpy             # 视觉风格配置（Ren'Py 内置 GUI 参数）
└── options.rpy         # 游戏基础设置（分辨率 1920x1080、自动存档等）
```

**文件加载顺序**：Ren'Py 按字母顺序加载 `.rpy`，用 `init offset` 控制优先级（`systems.rpy` 用 `-1`，GUI 文件用 `-2`）。

设计文档见 [`文本/`](../文本/) 目录（剧情、玩法、场景、角色设定等）。

## 核心系统

**GameState 类**（定义于 `systems.rpy`，在 `script.rpy` 中以 `gs = GameState()` 实例化）：
- `gs.add_rationality(n)` / `gs.add_panic(n)` — 增减理性/恐慌值
- `gs.get_panic_stage()` — 返回当前恐慌阶段（1–3）

**恐慌三阶段**：
| 值域 | 阶段 | 视觉效果 |
|------|------|---------|
| 1–2 | 疑虑 | 心跳音、黑角叠层、流言气泡 |
| 3–4 | 惊惧 | 幻听、文字红化、限时决策、选项抖动 |
| 5+  | 癫狂 | 幻视、理性选项锁死、强制行为 |

**玩法循环**：热区探索（获取线索）→ 三选一抉择（选项可被热区解锁）→ 数值变动（+理性 / +恐慌）→ 视觉氛围污染

## 命名规范

| 类型 | 格式 | 示例 |
|------|------|------|
| label | `{章节}_{场景}_{事件}` | `chapter1`, `hotspot_scene_1_1`, `choice_1_1_A` |
| screen | `{功能}` 或 `{功能}_screen` | `evidence_pouch`, `hotspot_exploration_ch1` |
| image | `{角色名}` 或 `bg_{地点}` | `wudongming`, `bg_deqing` |
| character | `define {变量} = Character(...)` | `define wu = Character("吴东明", ...)` |
| 全局变量 | `default {名} = ...` | `default evidence_list = []` |
| 函数 | `snake_case` | `add_rationality()`, `get_panic_stage()` |

## 视觉设计规范

**目标平台**：手机横屏 1920×1080

| 元素 | 规范值 |
|------|-------|
| 色调 | 水墨深黑系：背景 `#0a0a14`、UI框 `#1a1a2e`、文字 `#d4c5a9` |
| 字体 | `simhei.ttf`（中文黑体） |
| 对话文本 | 38px |
| 角色名 | 42px |
| 选项按钮 | 36px |
| 转场 | 统一使用 `dissolve` |
| 立绘裁剪 | `crop(200, 0, 1328, 1400)`，单人 `zoom 0.55`，双人 `zoom 0.50` |
| 立绘对齐 | `yalign 0.88`（底部对齐对话框顶部） |

完整参数见 [rules_gamecode.md](../rules_gamecode.md)。

## 开发约定

- **修改前先讨论**：所有设计变更需经用户确认后再实施（参见 [SESSION_RULES.md](../文本/SESSION_RULES.md)）
- **只改配置/数据**：代码修改仅限玩法/剧情相关的配置文件，不主动重构逻辑
- **不直接运行 `.rpy`**：测试必须通过 Ren'Py Launcher，terminal 中运行 Python 对游戏无效
- **立绘/音频资源**：放入 `game/images/` 和 `game/audio/`，Ren'Py 自动识别，无需显式 import

## 待开发内容

- 第二章（萧山集市）、第三章（县令对峙+四种结局）
- AI NPC：动态流言生成、自由审讯模式、AI皇帝朱批系统（见 [文本/AI NPC.md](../文本/AI%20NPC.md)）
