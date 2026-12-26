# Chrome 沙拉查词同步到 Anki · Saladict for Chrome → Anki

[中文](#zh) · [English](#english) · **[下载插件 / Download .ankiaddon](https://github.com/helloLeila/anki-saladict-sync/releases/download/v20261226.6/saladict-sync-20261226.6.ankiaddon)** · [Releases](https://github.com/helloLeila/anki-saladict-sync/releases/latest)

**Anki 桌面插件**，把你在 Chrome 沙拉查词生词本里收藏的词批量做成复习卡，保留释义、原句和笔记。

An **Anki desktop add-on** that turns words saved in Saladict for Chrome into flashcards with definitions, original sentences and notes.

<a id="zh"></a>

[安装步骤](#二-安装-anki-和两个插件) · [第一次同步](#三-第一次同步) · [常见问题](#四-常见问题)

比如，一篇论文这样描述实验结果。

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

1. 打开 [GitHub 最新发布页](https://github.com/helloLeila/anki-saladict-sync/releases/latest)，展开 **Assets**，下载文件名以 `.ankiaddon` 结尾的附件。已有安装包可跳过这一步。
2. 在 Anki 里点 **工具 → 插件 → 从文件安装**（Install from file）。选中刚下载的文件，例如 `saladict-sync-20261226.6.ankiaddon`，确认安装。
3. 检查 AnkiConnect 和「沙拉生词同步」都已启用，按下方的「检查安装结果」操作。

<a id="从源码手动安装"></a>

#### 2.3.2 从源码手动安装

1. 在 [GitHub 仓库](https://github.com/helloLeila/anki-saladict-sync) 点 **Code → Download ZIP**，解压 `anki-saladict-sync-main.zip`。如果已经执行过 `git clone`，直接打开克隆目录。找到同时包含 `__init__.py`、`manifest.json` 和 `vendor` 的那一层。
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

**打开 `addons21/leila_saladict_sync/` 就应看到 `__init__.py`。** 如果中间还隔着一层 `anki-saladict-sync-main`，把上图列出的内容移到上一层。

### （四） 检查安装结果

1. 如果 Anki 还在运行，完全退出它（Mac 按 `⌘Q`）。重新打开 Anki，进入要接收生词的用户。
2. 点 **工具 → 同步沙拉生词**。看到「Anki 用户」「Chrome 配置」「目标牌组」三项就说明菜单已加载。只检查安装时点 **取消**，不会写入笔记。要验证导入，请继续第三节。

## 三. 第一次同步

### （一） 选好生词本和目标牌组

在 Anki 里点 **工具 → 同步沙拉生词**。主窗口顶部的 Sync 按钮用于 Anki 自己的同步，本插件从「工具」菜单启动。

| 窗口中的选项 | 怎么选 |
| --- | --- |
| Anki 用户 | 确认这里显示的是接收生词的本地用户。要更换时点「切换用户…」，打开目标用户后再点「工具 → 同步沙拉生词」。 |
| Chrome 配置 | 只有一个可用配置时自动选中。有多个时选第一节记下的目录名，例如 `Profile 2`。 |
| 目标牌组 | **每次打开都默认选中列表第一项。** 要导入刚才创建的子牌组，请手动选 `英语::生词`。 |

确认后点 **开始同步**，保持 Anki 和当前用户打开。插件按日期从新到旧处理词条。首次导入时，如果当前用户还没有 `Saladict Word` 笔记类型，插件会自动创建它和卡片模板。

### （二） 在 Anki 里找到新卡片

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
| 找不到下载文件 | 在 [Releases](https://github.com/helloLeila/anki-saladict-sync/releases) 的 Assets 下选择 .ankiaddon 文件 |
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

等当前同步结束后，到 [最新发布页](https://github.com/helloLeila/anki-saladict-sync/releases/latest) 下载新版 `.ankiaddon`，再用「从文件安装」更新。手动复制过源码的用户也可以用这个方法更新。单独执行 `git pull` 只会更新克隆目录，已复制到 Anki 的文件需要另行更新。后台同步脚本在下次同步时生效。菜单和配置窗口的改动由 Anki 启动时加载，需完全退出并重新打开 Anki 一次才能生效。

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
git clone https://github.com/helloLeila/anki-saladict-sync.git
cd anki-saladict-sync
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

[GitHub Actions 测试记录](https://github.com/helloLeila/anki-saladict-sync/actions/runs/51935249732)中，Windows Server 2025 x64 的 CPython 3.10、3.11、3.12、3.13、3.14 和 macOS 15 的 CPython 3.13、3.14 都通过了运行时预检和自动化测试。Windows 上的 CPython 3.9 尚未验证。Windows 验收还需用独立测试用户和合成生词检查安装、配置、首次导入与重复同步。

macOS 已用合成数据在 CPython 3.9.6、3.10.21、3.11.16、3.12.14、3.13.4、3.13.17 和 3.14.7 上完成隔离回归，其中 3.13.17 来自 Anki 26.11 内置解释器。仓库中的 24 项测试覆盖动态库解压、互斥锁、Windows 路径、快照复制、基础卡与填空卡校验、批量报错提示、首次自动创建、已有类型复用、缺字段阻断、创建超时重试、手动选择、目录校验、查询缺失、写入内容不符及批次间切换用户或牌组。真实 Chrome 生词库及各版本 Anki 桌面安装仍待验证。

入口在 [__init__.py](__init__.py)，[reader.py](reader.py) 定位并复制数据库，[v8_decoder.py](v8_decoder.py) 解码词条，[sync.py](sync.py) 完成去重和写入核验。随包依赖的许可证见 [licenses](licenses/)。

## 七. 开源许可

本项目的原创代码按 [GNU Affero General Public License 第 3 版或任何后续版本](LICENSE)（`AGPL-3.0-or-later`）发布。[源码与构建说明](https://github.com/helloLeila/anki-saladict-sync#六-开发与验证)可公开查阅。

随包提供的 [dfindexeddb](licenses/dfindexeddb-20260210/LICENSE) 使用 Apache-2.0 许可证，[libzstd](licenses/libzstd-1.5.7/LICENSE) 使用 BSD 许可证。两种平台使用的 libzstd 版本均为 [1.5.7](https://github.com/facebook/zstd/releases/tag/v1.5.7)。

<a id="english"></a>

## English

[中文](#zh) · [Installation](#install) · [First sync](#first-sync) · [Troubleshooting](#help)

Imagine you come across this sentence in a paper.

> The results were **robust** across different datasets.

What stayed consistent when the researchers changed datasets? Select `robust` in Chrome, look it up in Saladict and save the meaning that fits here along with the sentence. Then keep reading.

When you finish reading, open **Tools → 同步沙拉生词** in Anki, select a deck and click **开始同步**. The next time Anki shows you *robust*, try to recall what the authors were describing before you turn the card over. Check the definition and the original sentence, then rate your recall so Anki can schedule your next review.

**Platforms.** Apple Silicon Macs and Windows x64 (beta) use the same file. Windows desktop installation and live imports still need verification. Intel Macs, Windows on ARM, 32-bit Windows and Linux are unsupported.

**Your data.** The first sync reads the entire Saladict word list for the Chrome profile you select. Notes may include personal annotations, source sentences, page titles and full URLs, including query parameters. If you sync your Anki collection to AnkiWeb, those fields can travel with it.

### 1. Save a word in Chrome

1. Open [Saladict in the Chrome Web Store](https://chromewebstore.google.com/detail/cdonnmffkdaoajfknoeeecmchibpmkmg) in the profile you use for reading. Click **Add to Chrome → Add extension**. Open the extensions menu and pin Saladict.
2. Select `robust` in the sentence above and open the lookup panel. You can also click the toolbar icon and type the word.
3. Click the heart to save the word. Check the definition and sentence in the editor, then save. Open Saladict’s vocabulary list from the extension’s context menu and check that `robust` is there. Lookup history alone does not count. [Saladict manual](https://saladict.crimx.com/manual)
4. If you use several profiles, open `chrome://version` in this window. Note the last folder of **Profile Path**, such as `Default` or `Profile 2`.

<a id="install"></a>

### 2. Install Anki and both add-ons

1. Download [Anki Desktop](https://apps.ankiweb.net/#download). On [macOS](https://docs.ankiweb.net/manual/platform/mac/installing), open the DMG and drag Anki to Applications. On [Windows](https://docs.ankiweb.net/manual/platform/windows/installing), run the x64 installer. Open Anki, complete the first launch and select a profile.
2. Use an existing regular deck or choose **Create Deck**. Enter `English::Vocabulary` to create a subdeck called Vocabulary under English.
3. Install [AnkiConnect](https://ankiweb.net/shared/info/2055492159) through **Tools → Add-ons → Get Add-ons**. Enter `2055492159` and confirm. This code is for AnkiConnect only.
4. Download the `.ankiaddon` file under **Assets** on the [latest release page](https://github.com/helloLeila/anki-saladict-sync/releases/latest). In **Tools → Add-ons → Install from file**, select the file as downloaded. Leave it compressed.
5. Make sure both AnkiConnect and **沙拉生词同步** are enabled. Quit Anki completely (⌘Q on macOS), reopen it and look for **Tools → 同步沙拉生词**. The add-on’s own controls are in Chinese. Choose **取消** (Cancel) to check the dialog without importing anything.

#### Manual installation from a ZIP or Git clone

If you already installed the release file, skip this section.

1. Extract **Code → Download ZIP** or open your clone. Locate the folder containing `__init__.py`, `manifest.json` and `vendor`.
2. Open **Tools → Add-ons → View Files** in Anki. If it opens inside another add-on, go up to `addons21`. Leave the folder open and quit Anki.
3. Create `leila_saladict_sync` under `addons21`. Copy the following files and both complete directories from the source folder. If this add-on is already there, use the update instructions below.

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

Check that `addons21/leila_saladict_sync/__init__.py` exists directly at this path. An extra `anki-saladict-sync-main` folder prevents loading. Reopen Anki and check the Tools menu.

<a id="first-sync"></a>

### 3. Import and review your cards

Open **Tools → 同步沙拉生词**. The main toolbar’s Sync button handles Anki’s own collection sync.

| Control | What to select |
| --- | --- |
| Anki 用户 | The active Anki profile. To change it, click **切换用户…** (Switch Profile), select the profile and reopen the dialog. |
| Chrome 配置 | Select the folder name from `chrome://version`. A single available profile is selected automatically. |
| 目标牌组 | The first regular deck is selected each time. Choose `English::Vocabulary` if you created it above. |

Click **开始同步** (Start sync) and keep this profile open. The add-on reads the newest entries first and creates the `Saladict Word` note type if needed.

If `robust` is your only saved word and is new to this profile, expect **已核对 1 条，新增 1 条，跳过 0 条** (1 checked, 1 added, 0 skipped). Open **Browse**, paste the search below and press Enter. Substitute your actual deck name.

```text
deck:"English::Vocabulary" note:"Saladict Word" tag:Saladict
```

Select the note and click **Preview**. Check the word on the front and the definition and sentence on the back. Repeat the import with the same data and expect **新增 0 条** (0 added).

Run the same command from Tools after each reading session. The add-on skips entries that match an existing date value or a word after trimming whitespace and ignoring case. This applies across all decks in the current profile for this note type. To find a word saved elsewhere, search for `note:"Saladict Word" tag:Saladict`. Editing or deleting a word in Saladict leaves the existing Anki note intact.

<a id="help"></a>

### 4. Troubleshooting and updates

| Problem | What to check |
| --- | --- |
| Missing download or menu item | Find the `.ankiaddon` under [Releases](https://github.com/helloLeila/anki-saladict-sync/releases), enable it in **Tools → Add-ons** and restart Anki. |
| Start button disabled | Select a Chrome profile and a regular deck. Create a deck if needed and reopen the dialog. |
| No saved words found | Check the folder in `chrome://version`, the word list and the extension ID `cdonnmffkdaoajfknoeeecmchibpmkmg` in `chrome://extensions`. |
| AnkiConnect unavailable | Enable AnkiConnect and open your profile. The add-on uses API v6 at `127.0.0.1:8765` and has no API key setting. |
| Profile or deck mismatch | Use **File → Switch Profile**, then reopen the dialog and reselect the deck. |
| Note type or fields missing | Check capitalization and required fields in **Tools → Manage Note Types**. |
| Python unavailable | Check the interpreter architecture and the bundled libzstd DLL or dylib. See the runtime requirements below. |
| Unknown Blink or V8 format | The decoder handles a subset of Blink 21 and V8 15–16. Report the version and error message without sharing private records. |
| Verification failed | Look up the note ID and field in Anki’s Browse window. Earlier batches may already be saved. Retry after checking the notes. |

To update, wait for the current import to finish and install the latest release file. Worker changes apply on the next sync. Restart Anki to load menu changes. Pulling changes into a separate Git clone only updates that clone.

### 5. Customize the note type and templates

The first import creates a basic note type called `Saladict Word` if needed. Existing templates and styling are preserved. If required fields are missing, the import stops and lists them.

To set it up manually, go to **Tools → Manage Note Types → Add**, choose **Basic**, and name it `Saladict Word`. Under **Fields**, rename Front to `Text` and Back to `Translation`. Add the other eight fields and move `Date` to the first position. Field names are case-sensitive.

| Field | Value |
| --- | --- |
| `Date` | Date value used for duplicate detection |
| `Text` | Word or phrase, also used for duplicate detection |
| `Translation` | Saved definition or translation |
| `Context` | Original sentence or passage |
| `ContextCloze` | Plain context for basic cards, cloze markup for cloze cards |
| `Note` | Personal annotation |
| `Title` | Source page title |
| `Url` | Source URL |
| `Favicon` | Reserved, currently empty |
| `Audio` | Reserved, currently empty |

Open **Cards** and save these templates for a basic card.

**Front**

```html
<div>{{Text}}</div>
```

**Back**

```html
{{FrontSide}}
<hr id="answer">
{{#Translation}}<div>{{Translation}}</div>{{/Translation}}
{{#Context}}<p>{{Context}}</p>{{/Context}}
{{#Note}}<p>{{Note}}</p>{{/Note}}
{{#Title}}<small>{{Title}}</small>{{/Title}}
```

For fill-in-the-blank practice, choose **Cloze** when creating the note type, keep the ten fields above and use `{{cloze:ContextCloze}}` on both sides. [Anki note types and fields](https://docs.ankiweb.net/manual/editing)

### 6. Build and test

#### Build from source

With Git installed, run these commands in a terminal or PowerShell. If you already have a clone, open its root directory instead.

```bash
git clone https://github.com/helloLeila/anki-saladict-sync.git
cd anki-saladict-sync
```

Run the following command from the folder containing `__init__.py` and `manifest.json`.

```bash
git archive --format=zip --output=../saladict-sync-20261226.6.ankiaddon HEAD -- __init__.py manifest.json reader.py sync.py v8_decoder.py vendor licenses LICENSE
```

The output appears one directory above the repository. Running the command again replaces that file. It packages committed files from `HEAD`, including licenses. The add-on entry point must be at the root of the archive. [Anki packaging guide](https://docs.ankiweb.net/addons/sharing)

#### Runtime and storage

The worker needs an independently executable CPython 3.9–3.14 interpreter matching the platform. It checks Anki’s bundled runtime first. Windows also checks Python registry entries and PATH. If Anki provides only an embedded runtime, a compatible standalone interpreter is required. Node.js and additional Python packages are unnecessary.

On Windows, the add-on looks for profiles in `%LOCALAPPDATA%\Google\Chrome\User Data` and uses a byte-range lock to prevent concurrent imports. The bundled [Zstandard 1.5.7](https://github.com/facebook/zstd/releases/tag/v1.5.7) Windows DLL comes from `zstd-v1.5.7-win64.zip`. Its SHA-256 is `8f07e1112ed283e5cd2798833e9a3c32d8961381bc36da04af57a1b0ca9bd40b`.

The add-on copies Saladict record files to a temporary folder, removes the copy after reading and writes through local AnkiConnect in batches of up to 50. A decoding error stops the import before writes. A later failure can leave completed batches in Anki.

#### Run isolated checks

From the repository root, run the following commands. On Windows, use `python.exe` in place of `python3`. The preflight prints `ready` on success. The tests use synthetic data and mock AnkiConnect. Start normal imports from the Tools menu. The worker’s `--sync` option is for internal use.

```bash
python3 -ISB sync.py --check-runtime
python3 -ISB tests/test_sync.py
```

[CI results](https://github.com/helloLeila/anki-saladict-sync/actions/runs/51935249732) cover Windows Server 2025 x64 with CPython 3.10–3.14 and macOS 15 with CPython 3.13–3.14. Windows Python 3.9 remains untested. Local macOS checks also passed on 3.9.6, 3.10.21, 3.11.16, 3.12.14, 3.13.4, Anki’s 3.13.17 and 3.14.7. The 24 tests cover decompression, locking, profile paths, decoding, note creation, retries and write verification. Live Chrome data and end-to-end desktop installation still need verification.

[Menu](./__init__.py) · [Chrome reader](reader.py) · [V8 decoder](v8_decoder.py) · [Sync and verification](sync.py)

### 7. License

Original project code is licensed under the [GNU Affero General Public License, version 3 or later](LICENSE) (`AGPL-3.0-or-later`). Bundled [dfindexeddb](licenses/dfindexeddb-20260210/LICENSE) and [libzstd](licenses/libzstd-1.5.7/LICENSE) retain their Apache-2.0 and BSD licenses respectively.
