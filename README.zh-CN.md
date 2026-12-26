# Anki 插件：将 Chrome 沙拉查词生词本手动同步到 Anki

[English](./README.md) · **简体中文**

这款 **Anki 桌面插件**能把 Chrome 沙拉查词生词本里的单词、释义、原句和笔记批量做成复习卡。

**每次同步都要手动启动，同步期间请一直开着 Anki。** 在 Chrome 里收藏生词时，Anki 可以关着。准备导入时，在同一台电脑上打开 Anki 桌面版，点 **工具 → 同步沙拉生词**，确认 Chrome 配置和目标牌组，再点 **开始同步**。只打开 Anki 不会自动导入新词。

**[下载插件（.ankiaddon）](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/download/v20261226.6/saladict-sync-20261226.6.ankiaddon)** · [最新版本](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/latest) · [安装步骤](#二-安装-anki-和两个插件) · [第一次同步](#三-第一次同步) · [常见问题](#四-常见问题)

读论文时，你可能会在实验结果里看到这样一句话。

> The results were **robust** across different datasets.

这里的 `robust` 怎么理解？换了几个数据集，实验结果依然稳定。读到这里，在 Chrome 里选中 `robust`，用沙拉查词把「稳健的」和这句原文一起存进生词本，接着读。

读完手头几篇论文，打开 Anki，点 **工具 → 同步沙拉生词**，选择「英语::生词」牌组，点 **开始同步**。插件会跳过重复词条，把新词做成卡片。

复习时，卡片正面只有 **robust**。先回想作者说的是什么、在什么条件下依然稳定，再翻到背面，看看当时保存的释义和原句。给这次回忆打分后，Anki 会安排下次复习。

**已经安装 Anki 和 AnkiConnect？** 下载上方的 `.ankiaddon`，在 Anki 里点 **工具 → 插件 → 从文件安装**，选中原文件，重启 Anki。若你下载的是源码 ZIP 或已用 Git 克隆仓库，可按[手动安装步骤](#从源码手动安装)操作。

**首次同步会读取所选 Chrome 配置的整个生词本。** 导入的笔记可能包含上下文、个人笔记、网页标题和完整网址（包括查询参数）。如果使用 Anki 的云同步，这些内容可能随笔记同步到 AnkiWeb。

适用平台为 Apple Silicon Mac 和 Windows x64（测试版），两者使用同一个安装包。Windows 仍待桌面安装和实际导入验证。Intel Mac、Windows ARM64、32 位 Windows 和 Linux 暂未支持。

## 一. 在 Chrome 里收藏一个词

1. 在平时用来查词的 Chrome 窗口打开 [沙拉查词-聚合词典划词翻译](https://chromewebstore.google.com/detail/cdonnmffkdaoajfknoeeecmchibpmkmg?hl=zh-CN)。点 **添加至 Chrome → 添加扩展程序**。
2. 点地址栏右侧的拼图图标，找到「沙拉查词」，点旁边的图钉。以后点工具栏里的沙拉查词图标就能打开查词面板。
3. 在本页的英文例句中选中 `robust`。如果选词后出现小图标，把鼠标移到上面打开面板。也可以直接点工具栏里的沙拉查词图标，输入 `robust` 查询。
4. 点查词面板上的心形图标，把这个词加入生词本。如果弹出编辑框，检查释义和例句，保存后再关闭。
5. 右键点工具栏里的沙拉查词图标，打开 **生词本**，确认能找到 `robust`。**只出现在查词历史里的词不会导入。** [沙拉查词使用手册](https://saladict.crimx.com/manual)

如果你有多个 Chrome 用户，在刚才收藏单词的窗口中打开 `chrome://version`。找到「个人资料路径」（Profile Path），记下最后一段。路径以 `Profile 2` 结尾，稍后就在 Anki 里选 `Profile 2`。

## 二. 安装 Anki 和两个插件

### （一） 安装 Anki 桌面版

打开 [Anki 官方下载页](https://apps.ankiweb.net/#download)，选择电脑对应的系统。已经能看到 Anki 牌组列表的用户可以跳到下一步。

| 系统 | 安装方法 |
| --- | --- |
| [macOS 安装说明](https://docs.ankiweb.net/manual/platform/mac/installing) | 下载 Mac 版，打开 `.dmg`，把 Anki 拖入「应用程序」。从「应用程序」里双击 Anki。 |
| [Windows 安装说明](https://docs.ankiweb.net/manual/platform/windows/installing) | 在「设置 → 系统 → 系统信息」核对处理器为 x64，下载 Windows x64 安装程序。双击运行，按提示完成安装，再从开始菜单打开 Anki。 |

首次启动时，按提示完成版本和语言选择。进入牌组列表，点底部的 **创建牌组**（Create Deck），输入 `英语::生词` 并确认。两个半角冒号表示在「英语」下面创建「生词」子牌组。也可以直接用已有的普通牌组。

### （二） 用编号安装 AnkiConnect

[AnkiConnect](https://ankiweb.net/shared/info/2055492159) 负责让同步插件把笔记写进当前打开的 Anki 用户。

1. 在 Anki 菜单栏点 **工具 → 插件**（Tools → Add-ons）。
2. 点 **获取插件**（Get Add-ons），输入 `2055492159`，点「确定」。
3. 等安装完成，确认插件列表里有 AnkiConnect。先留在这个窗口，装好下一个插件后一起重启。

### （三） 从 GitHub 安装「沙拉生词同步」

**下面两种方式选一种即可。** 编号 `2055492159` 只用于 AnkiConnect。

| 你拿到的文件 | 安装方式 |
| --- | --- |
| Releases 里的 `.ankiaddon` 安装包 | 推荐。直接用 Anki 的「从文件安装」，无需解压 |
| Code → Download ZIP、Source code (zip) 或 Git 克隆的目录 | 把运行文件复制到 Anki 插件目录，无需重新打包 |

#### 2.3.1 从文件安装（推荐）

1. 打开 [GitHub 最新发布页](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/latest)，展开 **Assets**，下载文件名以 `.ankiaddon` 结尾的附件。已有安装包可跳过这一步。
2. 在 Anki 里点 **工具 → 插件 → 从文件安装**（Install from file）。选中刚下载的文件，例如 `saladict-sync-20261226.6.ankiaddon`，确认安装。
3. 检查 AnkiConnect 和「沙拉生词同步」都已启用，按下方的「检查安装结果」操作。

<a id="从源码手动安装"></a>

#### 2.3.2 从源码手动安装

1. 在 [GitHub 仓库](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki) 点 **Code → Download ZIP**，解压 `anki-addon-manually-sync-saladict-from-chrome-to-anki-main.zip`。如果已经执行过 `git clone`，直接打开克隆目录。找到同时包含 `__init__.py`、`manifest.json` 和 `vendor` 的那一层。
2. 在 Anki 中点 **工具 → 插件 → 查看文件**（View Files）。如果打开的是某个插件的文件夹，向上返回一级，直到当前文件夹名为 `addons21`。保留这个文件管理器窗口，完全退出 Anki。[Anki 插件目录说明](https://docs.ankiweb.net/addons/addon-folders)
3. 在 `addons21` 里新建 `leila_saladict_sync` 文件夹。若已有同名文件夹，请按第四节更新已有插件，避免重复安装。
4. 从第 1 步的源码目录复制下图所列的文件和两个完整子文件夹。保留原来的 Git 工作目录，方便以后拉取更新。想生成可分享的单文件安装包，可按[第六节](#六-开发与验证)打包。

```text
addons21/
└── leila_saladict_sync/
    ├── __init__.py
    ├── manifest.json
    ├── reader.py
    ├── sync.py
    ├── v8_decoder.py
    ├── LICENSE
    ├── vendor/
    └── licenses/
```

**打开 `addons21/leila_saladict_sync/` 就应看到 `__init__.py`。** 如果中间还隔着一层 `anki-addon-manually-sync-saladict-from-chrome-to-anki-main`，把上图列出的内容移到上一层。

### （四） 检查安装结果

1. 如果 Anki 还在运行，完全退出它（Mac 按 `⌘Q`）。重新打开 Anki，进入要接收生词的用户。
2. 点 **工具 → 同步沙拉生词**。看到「Anki 用户」「Chrome 配置」「目标牌组」三项就说明菜单已加载。只检查安装时点 **取消**，不会写入笔记。要验证导入，请继续第三节。

<img src="docs/images/anki-tools.png" width="285" alt="Anki 的 Tools 菜单底部高亮显示「同步沙拉生词」">

## 三. 第一次同步

### （一） 选好生词本和目标牌组

在 Anki 里点 **工具 → 同步沙拉生词**。主窗口顶部的 Sync 按钮用于 Anki 自己的同步，本插件从「工具」菜单启动。

| 窗口中的选项 | 怎么选 |
| --- | --- |
| Anki 用户 | 确认这里显示的是接收生词的本地用户。要更换时点「切换用户…」，打开目标用户后再点「工具 → 同步沙拉生词」。 |
| Chrome 配置 | 只有一个可用配置时自动选中。有多个时选第一节记下的目录名，例如 `Profile 2`。 |
| 目标牌组 | **每次打开都默认选中列表第一项。** 要导入刚才创建的子牌组，请手动选 `英语::生词`。 |

<img src="docs/images/sync-dialog.png" width="449" alt="同步窗口中 Chrome 配置为 Default，目标牌组为 AI">

图中的 `Default` 和 `AI` 是示例。请选择收藏生词时使用的 Chrome 配置，以及你想用来复习的牌组。

确认后点 **开始同步**。**看到「已核对、新增、跳过」的统计提示后再关闭 Anki 或切换用户。** 插件按日期从新到旧处理词条。首次导入时，如果当前用户还没有 `Saladict Word` 笔记类型，插件会自动创建它和卡片模板。

### （二） 在 Anki 里找到新卡片

<img src="docs/images/anki-deck.png" width="705" alt="Anki 牌组列表中，AI 牌组的 New 栏显示 8 张新卡">

同步完成后，回到 **牌组**（Decks）页面，找到刚才选的牌组。图中 `AI` 牌组的 **New** 栏显示 8 张新卡。点击牌组名就能开始学习。本次导入了多少条笔记，查看同步完成提示里的「新增」。

如果生词本只有 `robust`，而且当前用户还没导入过这个词，预期提示如下。

```text
本地 Anki 已核对 1 条，新增 1 条，跳过 0 条。
```

1. 点 Anki 主窗口的 **浏览**（Browse），把下面的查询粘贴到搜索框并回车。用其他牌组时，把 `英语::生词` 换成完整牌组名。

   ```text
   deck:"英语::生词" note:"Saladict Word" tag:Saladict
   ```

2. 选中结果，在字段区检查 `Text`、`Translation` 和 `Context`。点 **预览**（Preview），翻到背面核对释义和例句。
3. 保持生词本和 Anki 内容不变，再用相同选项同步一次。**第二次应显示新增 0 条。**

### （三） 以后怎么同步

每次收藏新词后，回到 **工具 → 同步沙拉生词**，确认目标牌组，再点 **开始同步**。插件只添加新笔记。修改沙拉查词里的释义不会覆盖已有笔记，删除生词也会保留 Anki 里的卡片。

插件会查找当前用户所有牌组里的 `Saladict Word` 笔记。日期值相同，或单词去掉首尾空格并忽略大小写后相同，都会跳过。**换一个牌组再同步也会跳过已有词。** 要查找这些词，可以在「浏览」中搜索 `note:"Saladict Word" tag:Saladict`，去掉牌组限制。

## 四. 常见问题

### （一） 安装和同步排错

| 现象 | 检查方法 |
| --- | --- |
| 找不到下载文件 | 在 [Releases](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases) 的 Assets 下选择 .ankiaddon 文件 |
| 「开始同步」是灰色的 | 选中 Chrome 配置和目标牌组。没有普通牌组时，回到 Anki 创建牌组，再打开同步窗口 |
| 找不到“同步沙拉生词” | 到 **工具 → 插件** 确认已安装并启用“沙拉生词同步”，然后重启 Anki |
| AnkiConnect 未就绪 | 检查插件是否启用、目标用户是否已打开。本版使用 API v6 和默认本地端口，未提供 API 密钥配置 |
| Anki 用户或牌组不匹配 | 通过 **文件 → 切换用户** 打开目标用户，重新打开同步对话框并选择该用户已有的普通牌组 |
| 找不到数据库或未读到生词 | 回到收藏单词的窗口，在 `chrome://version` 核对配置目录。在 `chrome://extensions` 打开沙拉查词详情，确认扩展 ID 为 `cdonnmffkdaoajfknoeeecmchibpmkmg`，再检查生词本中有已保存的词条 |
| 提示笔记类型或字段错误 | 在「工具 → 管理笔记类型」中核对 `Saladict Word` 的大小写和空格，按提示补齐字段后重试 |
| 未找到可加载插件依赖的 Python | 检查解释器架构和 vendor 中的 libzstd 动态库，macOS arm64 用 .dylib，Windows x64 用 .dll |
| 不支持的 Blink、V8 版本或标签 | 当前解码器支持 Blink 21、V8 15 和 16 的部分结构。反馈时附版本和错误提示即可，省略个人词条和数据库 |
| 写入核验失败 | 按提示中的笔记编号和字段在 Anki 的「浏览」（Browse）窗口中核对。部分笔记可能已经写入，重复同步会跳过已有词条 |

### （二） 更新插件

等当前同步结束后，到 [最新发布页](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/latest) 下载新版 `.ankiaddon`，再用「从文件安装」更新。手动复制过源码的用户也可以用这个方法更新。单独执行 `git pull` 只会更新克隆目录，已复制到 Anki 的文件需要另行更新。后台同步脚本在下次同步时生效。菜单和配置窗口的改动由 Anki 启动时加载，需完全退出并重新打开 Anki 一次才能生效。

## 五. 自定义笔记类型和卡片模板

当前用户已有 `Saladict Word` 时，插件复用原模板和样式。缺字段时会列出缺项并暂停导入。创建后若同步中断，再次同步会复用已创建的类型。

**可选的手动设置**（仅在希望自行建模板或自动创建失败时使用）

1. 进入 **工具 → 管理笔记类型 → 添加**，选 **基础**（Basic），将新类型命名为 `Saladict Word`。
2. 选中新建的类型，点 **字段**。把原正面字段改名为 `Text`，背面字段改名为 `Translation`。逐个添加其余八个字段，再把 `Date` 移至第一位。字段名区分大小写。
3. 点 **卡片**，将下方的正面模板和背面模板分别粘贴到对应区域并保存。

| 字段名 | 写入内容 |
| --- | --- |
| `Date` | 生词记录的日期值，参与去重 |
| `Text` | 单词或短语，参与去重 |
| `Translation` | 翻译 |
| `Context` | 原始上下文 |
| `ContextCloze` | 基础卡保存普通上下文，填空卡保存带挖空标记的上下文 |
| `Note` | 生词笔记 |
| `Title` | 来源网页标题 |
| `Url` | 来源网址 |
| `Favicon` | 预留，当前写入空字符串 |
| `Audio` | 预留，当前写入空字符串 |

**正面模板**

```html
<div>{{Text}}</div>
```

**背面模板**

```html
{{FrontSide}}
<hr id="answer">
{{#Translation}}<div>{{Translation}}</div>{{/Translation}}
{{#Context}}<p>{{Context}}</p>{{/Context}}
{{#Note}}<p>{{Note}}</p>{{/Note}}
{{#Title}}<small>{{Title}}</small>{{/Title}}
```

基础卡使用 `Context` 展示例句。想练习挖空时，可以在新建笔记类型时改选 **填空**（Cloze），保留上表字段，在正面和背面模板中都使用 `{{cloze:ContextCloze}}`。同一次设置只需选一种模板。[Anki 笔记类型与字段说明](https://docs.ankiweb.net/manual/editing)

## 六. 开发与验证

### （一） 从源码生成安装包

在已安装 Git 的电脑上操作。在终端或 PowerShell 中进入想存放项目的目录，执行以下命令。已经克隆过仓库的用户可以直接进入项目目录。

```bash
git clone https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki.git
cd anki-addon-manually-sync-saladict-from-chrome-to-anki
```

在仓库根目录应能看到 `__init__.py` 和 `manifest.json`。执行下面一条命令即可从当前提交生成安装包。

```bash
git archive --format=zip --output=../saladict-sync-20261226.6.ankiaddon HEAD -- __init__.py manifest.json reader.py sync.py v8_decoder.py vendor licenses LICENSE
```

文件位于仓库的**上一级目录**，名为 `saladict-sync-20261226.6.ankiaddon`。按第二节「从文件安装」的第 2 步继续。再次执行会更新同名文件。命令只打包 `HEAD` 中的运行文件和依赖许可证，工作区中尚未提交的改动不会进入安装包。

Anki 要求入口文件位于压缩包根目录。直接压缩整个仓库会多出一层目录。[Anki 插件打包说明](https://docs.ankiweb.net/addons/sharing)

### （二） 运行环境和数据处理

插件在本机临时目录复制所选配置中沙拉查词的数据库记录文件，读取结束后清理临时副本，经本机 AnkiConnect 的 `127.0.0.1:8765` 接口写入，每批最多 50 条。解码错误会在写入前中止。写入过程中失败时，已成功的批次可能已经保存，先查看统计和笔记内容，再按需重试。

插件需要可独立执行的 CPython 3.9–3.14。macOS 使用 arm64，Windows 使用 x64。优先寻找 Anki 随附的解释器，Windows 还会检查 Python 注册表项和 PATH。若 Anki 仅提供嵌入式运行时，需要已有的兼容 python.exe。插件无需 Node.js 或额外 Python 包。

Windows 从 `%LOCALAPPDATA%\Google\Chrome\User Data` 枚举配置，使用字节范围锁防止重复运行。安装包内的 libzstd 1.5.7 按平台加载。Windows DLL 取自 [Zstandard 官方发布包](https://github.com/facebook/zstd/releases/tag/v1.5.7) 的 `zstd-v1.5.7-win64.zip`，DLL 的 SHA-256 为 `8f07e1112ed283e5cd2798833e9a3c32d8961381bc36da04af57a1b0ca9bd40b`。

### （三） 执行隔离测试

在仓库根目录用对应平台的 CPython 执行以下两条命令。预检成功会打印 `ready`，测试使用模拟的 AnkiConnect。`sync.py` 仅支持运行时预检参数 `--check-runtime` 和插件内部调用参数 `--sync`。日常同步请只通过 **工具 → 同步沙拉生词** 操作。

```bash
python3 -ISB sync.py --check-runtime
python3 -ISB tests/test_sync.py
```

Windows 终端可将以上命令中的 `python3` 换成 `python.exe`。

[GitHub Actions 测试记录](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/actions/runs/51935249732)中，Windows Server 2025 x64 的 CPython 3.10、3.11、3.12、3.13、3.14 和 macOS 15 的 CPython 3.13、3.14 都通过了运行时预检和自动化测试。Windows 上的 CPython 3.9 尚未验证。Windows 验收还需用独立测试用户和合成生词检查安装、配置、首次导入与重复同步。

macOS 已用合成数据在 CPython 3.9.6、3.10.21、3.11.16、3.12.14、3.13.4、3.13.17 和 3.14.7 上完成隔离回归，其中 3.13.17 来自 Anki 26.11 内置解释器。仓库中的 24 项测试覆盖动态库解压、互斥锁、Windows 路径、快照复制、基础卡与填空卡校验、批量报错提示、首次自动创建、已有类型复用、缺字段阻断、创建超时重试、手动选择、目录校验、查询缺失、写入内容不符及批次间切换用户或牌组。真实 Chrome 生词库及各版本 Anki 桌面安装仍待验证。

入口在 [__init__.py](__init__.py)，[reader.py](reader.py) 定位并复制数据库，[v8_decoder.py](v8_decoder.py) 解码词条，[sync.py](sync.py) 完成去重和写入核验。随包依赖的许可证见 [licenses](licenses/)。

## 七. 开源许可

本项目的原创代码按 [GNU Affero General Public License 第 3 版或任何后续版本](LICENSE)（`AGPL-3.0-or-later`）发布。[源码与构建说明](#六-开发与验证)可公开查阅。

随包提供的 [dfindexeddb](licenses/dfindexeddb-20260210/LICENSE) 使用 Apache-2.0 许可证，[libzstd](licenses/libzstd-1.5.7/LICENSE) 使用 BSD 许可证。两种平台使用的 libzstd 版本均为 [1.5.7](https://github.com/facebook/zstd/releases/tag/v1.5.7)。
