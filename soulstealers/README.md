# 叫魂 Soulstealers — Ren'Py 游戏 Demo

基于孔飞力《叫魂：1768年中国妖术大恐慌》改编的文字冒险游戏。

> ⚠️ `.rpy` 文件是 Ren'Py 脚本，不能用 `python.exe` 直接运行。必须通过 Ren'Py SDK 启动。

---

## 快速开始

### 1. 下载 Ren'Py SDK

前往 [https://www.renpy.org/latest.html](https://www.renpy.org/latest.html) 下载对应系统的 SDK。

- Windows：下载 `.zip` 或 `.exe` 安装包
- 解压到任意目录（如 `C:\renpy-8.x.x`）

### 2. 设置项目目录

1. 打开 `renpy.exe`（Ren'Py Launcher）
2. 点击左下角 **"设置"** → **"项目目录"**
3. 将项目目录设置为 `soulstealers` 的 **父目录**，即：
   ```
   c:\Users\你的用户名\Desktop\mine\2026_AI\叫魂\
   ```
4. 返回主界面，左侧项目列表中应出现 **soulstealers**

### 3. 启动游戏

在 Ren'Py Launcher 中：
- 选中 `soulstealers`
- 点击 **"启动项目"**

---

## Android 打包（移动端）

1. 在 Ren'Py Launcher 中选中项目
2. 点击 **"Android"**
3. 首次使用需配置 Java JDK 和 Android SDK（Launcher 会引导安装）
4. 点击 **"构建 Android 包"** 生成 `.apk` 文件
5. 将 APK 传到手机安装即可

---

## 项目结构

```
soulstealers/
└── game/
    ├── script.rpy        # 主入口 + 序章（播放视频）
    ├── chapter1.rpy      # 第一章：暗流（3条分支）
    ├── characters.rpy    # 角色定义 + 图像映射
    ├── systems.rpy       # 核心系统（理性/恐慌/恐怖事件）
    ├── screens.rpy       # UI界面（主菜单/对话框/选项等）
    ├── gui.rpy           # 视觉风格配置
    ├── options.rpy       # 游戏基本设置
    ├── images/           # 角色立绘 & 场景背景
    │   ├── 主角.png
    │   ├── 农夫沈士良.png
    │   ├── 石匠吴东明.png
    │   └── 德清东水门.png
    └── video/
        └── 序章视频.mp4
```

---

## 当前已实现内容

| 章节 | 状态 | 内容 |
|------|------|------|
| 序章·御命 | ✅ 完成 | 播放序章视频（乾隆密令） |
| 第一章·暗流 | ✅ 完成 | 德清水门调查，含3条分支路线 |
| 第二章·狂热 | 🚧 待开发 | 萧山集市暴乱 + 审讯 |
| 第三章·抉择 | 🚧 待开发 | 县令对峙 + 四种结局 |

### 第一章分支

- **A. 暗中观察** → 理性+1, 恐慌+2, 触发流言低语
- **B. 质问沈士良** → 理性+2, 恐慌+1, 揭露私怨真相
- **C. 恐吓吴东明** → 恐慌+2, 触发视觉幻觉

---

## 核心系统

- **理性值**：冷静推理时增加，≥4 可解锁真相结局
- **恐慌值**：受群体恐慌影响时增加，触发幻听/幻视等心理恐怖效果
  - 1-2：疑虑（心跳、暗角）
  - 3-4：惊惧（幻听、文字扭曲）
  - 5+：癫狂（幻视、选项封锁）

---

## 可选：添加音效资源

在 `game/` 下创建 `audio/` 目录，放入以下音频文件可增强体验（非必需）：

```
game/audio/
├── ambient/
│   └── rain_construction.ogg   # 雨天工地环境音
└── sfx/
    ├── pile_driving.ogg        # 打桩声
    ├── whisper.ogg             # 幻听低语
    └── barrel_crash.ogg        # 木桶倒塌声
```

---

## 技术要求

- **Ren'Py SDK** 8.0+ （内含 Python 运行时，无需额外安装 Python）
- 分辨率：1920×1080（自动缩放适配移动端）
- 视频格式：MP4（H.264 编码）
