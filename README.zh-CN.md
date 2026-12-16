![明日方舟桌面干员：缄默德克萨斯、铃兰、克莱门莎、浊心斯卡蒂、塑心](assets/banner.webp)

# 明日方舟桌面干员

[English](README.md) | **简体中文**

博士，83 名干员已完成桌面部署准备。

这里收录《明日方舟》与《明日方舟：终末地》的 Q 版同人桌宠，可用于 Codex 和 ChatGPT 桌面应用。其中 69 名穿着时装。待机时，干员会正面陪着你；拖动时会跑起来，你打字时会看向光标。

**[查阅干员档案](CATALOG.zh-CN.md)**：按职业列出每名干员的动画、装扮名称和具体服饰。

| 职业 | 人数 | 在册干员（节选） |
| --- | ---: | --- |
| [先锋](CATALOG.zh-CN.md#vanguard) | 6 | 风笛、琴柳、焰尾、伊内丝 |
| [近卫](CATALOG.zh-CN.md#guard) | 15 | 史尔特尔、艾丽妮、仇白、塔露拉 |
| [重装](CATALOG.zh-CN.md#defender) | 10 | 年、泥岩、号角、黍 |
| [狙击](CATALOG.zh-CN.md#sniper) | 12 | 迷迭香、维什戴尔、提丰、菲亚梅塔 |
| [术师](CATALOG.zh-CN.md#caster) | 15 | 夕、澄闪、刻俄柏、莫斯提马 |
| [医疗](CATALOG.zh-CN.md#medic) | 3 | 凯尔希、夜莺、焰影苇草 |
| [辅助](CATALOG.zh-CN.md#supporter) | 12 | 铃兰、令、塑心、浊心斯卡蒂 |
| [特种](CATALOG.zh-CN.md#specialist) | 9 | 缄默德克萨斯、归溟幽灵鲨、阿斯卡纶 |
| [终末地](CATALOG.zh-CN.md#endfield) | 1 | 祀 |

## 部署干员

> [!IMPORTANT]
> 应用发现新宠物后，会自动把它上传到当前登录的账号，设置页里没有删除按钮。请先确认登录的是你想用的账号，并且只部署要用的干员。

### 选择部署或全员部署

需要 Python 3。先下载仓库，再启动安装脚本：

```bash
git clone --depth 1 https://github.com/xiaotwu/arknights-codex-pets.git
cd arknights-codex-pets
python3 install.py
```

浏览器会打开选择页面，列出全部干员。鼠标停留可看动作，点一下选中，再点**部署**一起安装。可以选中整个职业、搜索到的全部干员，或者一次选中 83 名。页面只在你的电脑上运行，点**完成并退出**或在终端按 Ctrl+C 即可关闭。

也可以直接写明要部署谁：

| 命令 | 部署 |
| --- | --- |
| `python3 install.py 铃兰 mudrock "Texas the Omertosa"` | 指定的干员，可用代号、中文名或英文名 |
| `python3 install.py --class 近卫 --class 医疗` | 整个职业，也可以写`终末地` |
| `python3 install.py --all` | 全部 83 名，也会全部上传到你的账号 |

- `--text`：不打开页面，在终端里按编号选择。
- `--list`：查看全部代号。
- `--dest 路径`：改用其他宠物文件夹，供支持同一 v2 格式的其他工具使用。

Windows 请把 `python3` 换成 `py -3`。已有的干员会跳过，不会被覆盖。

### 不下载仓库，只部署一名

把第一行的代号换成[档案](CATALOG.zh-CN.md)里的代号，然后在 macOS 或 Linux 终端运行：

```bash
id=suzuran
dir="${CODEX_HOME:-$HOME/.codex}/pets/$id"
url="https://raw.githubusercontent.com/xiaotwu/arknights-codex-pets/main/pets/$id"
mkdir -p "$dir" && curl -fsSL "$url/pet.json" -o "$dir/pet.json" && curl -fsSL "$url/spritesheet.webp" -o "$dir/spritesheet.webp"
```

### 选择出战

1. 打开应用的 **Settings → Mini & Pets**。
2. 点 **My pets** 旁的刷新按钮，选择干员。
3. 点 **Show mini**，让干员出现在桌面上。

没有显示的话，先检查 `~/.codex/pets/<代号>/` 里是否同时有 `pet.json` 和 `spritesheet.webp`。

### 更新干员

应用按文件夹名上传一次，之后一直使用账号里的副本，直接替换文件不会生效。要换成新版，请把新文件放进另一个文件夹名，例如 `suzuran-2`，再刷新。

## 行动记录

每名干员有 9 组动作和 16 个视线方向。

| 状态 | 干员的反应 |
| --- | --- |
| 待机 | 正面站立，呼吸、眨眼 |
| 左右拖动 | 朝拖动方向奔跑 |
| 鼠标悬停 | 原地跳一下 |
| 打招呼 | 挥手 |
| 等待你回复 | 伸手示意 |
| 工作中 | 思考、比划 |
| 审阅 | 低头细看 |
| 任务失败 | 垂头失落 |
| 输入文字 | 头转向光标 |

## 技术档案

```text
pets/<代号>/pet.json            名称、简介和版本
pets/<代号>/spritesheet.webp    无损动画图集
previews/<代号>.webp            动作预览
pets.json                       全部干员的资料
```

图集为 v2 格式：1536 × 2288 像素，8 列 11 行，每格 192 × 208，背景透明。`SHA256SUMS` 可用来核对下载的文件。

修改 `pets.json` 或图集后，运行 `python3 scripts/update_catalog.py`，它会检查全部干员并重新生成两份档案和校验文件。

## 声明

本项目为非官方、非商业的同人项目，独立于 Hypergryph、Yostar 和 OpenAI。《明日方舟》《明日方舟：终末地》及联动作品的角色设计、名称和原始素材的相关权利归各自权利人所有。

动画图集是以官方立绘为参考、用 AI 生图工具制作的同人作品，仓库不包含官方立绘。角色与装扮名称参考 [PRTS](https://prts.wiki/)，每名干员的出处见档案。
