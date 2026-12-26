# 沙拉生词同步 Anki 插件

在 Anki 桌面版中，将 Chrome 沙拉查词生词本中的新词、翻译、例句和笔记添加到所选牌组。每次手动同步只添加新笔记。Chrome 中删除的词仍会保留在 Anki 中。

**首次安装或卸载后重装，从「工具 → 插件」开始。** 安装并启用本插件、重启 Anki 后，「工具」菜单才会出现「同步沙拉生词」。点击它会打开配置窗口，点「开始同步」才会执行导入。

**平台状态**：Apple Silicon Mac 已完成隔离测试。Windows x64 为待验证版本，使用同一个安装包。Windows ARM64、32 位 Windows、Intel Mac 和 Linux 暂未支持。

## 一. 安装插件

### （一） 从本地文件安装

当前版本通过本地文件 `saladict-sync-20261226.5.ankiaddon` 安装。**`20261226.5` 仅为本地版本号，用于标识安装包。** 将来在 AnkiWeb 上架后，请从“沙拉生词同步”的 AnkiWeb 页面获取平台分配的插件编号。

1. 打开 Anki 的 **工具 → 插件**（Tools → Add-ons）。
2. 如果尚未安装 **AnkiConnect**，请在 [AnkiWeb 插件列表](https://ankiweb.net/shared/addons) 搜索 AnkiConnect，从其详情页的 Download 区域复制安装编号。在 Anki 插件窗口点 **获取插件**（Get Add-ons），输入该编号并确认安装 AnkiConnect。
3. 回到插件窗口，点 **从文件安装**（Install from file），直接选择 `saladict-sync-20261226.5.ankiaddon`，无需解压。
4. 确认 **AnkiConnect** 和 **沙拉生词同步** 都已启用。完全退出 Anki（macOS 可按 **⌘Q**），再重新打开并进入目标用户。
5. **只验证安装时**，点 **工具 → 同步沙拉生词**，检查窗口是否显示 Anki 用户、Chrome 配置和目标牌组，然后点 **取消**。这一步不会写入笔记。准备正式导入时，再按第二节检查设置。

### （二） 已加载插件的后台更新

更新前先等当前任务结束，再从文件安装新版。后台同步脚本在下次同步时生效。20261226.4 的目标牌组默认值属于菜单代码，需完全退出并重新打开 Anki 一次才能生效。

### （三） 已经用 Git 克隆仓库

在仓库根目录打开终端。这里应能看到 `__init__.py` 和 `manifest.json`。执行下面一条命令即可从当前提交生成安装包。

```bash
git archive --format=zip --output=../saladict-sync-20261226.5.ankiaddon HEAD -- __init__.py manifest.json reader.py sync.py v8_decoder.py vendor licenses
```

文件位于仓库的**上一级目录**，名为 `saladict-sync-20261226.5.ankiaddon`。按上一小节安装即可。再次执行会更新同名文件。命令只打包 `HEAD` 中的运行文件和依赖许可证，工作区中尚未提交的改动不会进入安装包。

Anki 要求入口文件位于压缩包根目录。直接压缩整个仓库会多出一层目录。[Anki 插件打包说明](https://docs.ankiweb.net/addons/sharing)

## 二. 首次同步前的设置

### （一） 确认 Chrome 生词本

在用于收藏生词的 Chrome 窗口打开 `chrome://extensions`，在沙拉查词详情中核对扩展 ID 为 `cdonnmffkdaoajfknoeeecmchibpmkmg`，并在生词本里至少保存一个词。

打开 `chrome://version`，记下“个人资料路径”的最后一段，例如 `Default` 或 `Profile 1`。同步对话框的 Chrome 下拉列表使用这个目录名，列出所有含上述扩展生词数据库的 Chrome 配置目录。

### （二） 准备 Anki 用户和牌组

1. 在 Anki 的 **文件 → 切换用户**（Switch Profile）中打开要写入的本地用户。
2. 确认该用户已有目标普通牌组，也可以使用普通子牌组，例如 `英语::生词`。如需新建，在牌组页点 **创建牌组**。

### （三） 自动创建笔记类型和卡片模板

首次使用可直接进入下一节。点「开始同步」后，插件会在读到生词并确认用户和牌组后检查当前用户的 `Saladict Word`。缺少该类型时，插件通过 AnkiConnect 创建包含下表十个字段的基础笔记类型，正面显示单词，背面显示翻译、例句、笔记和标题。

已有同名类型时，插件复用原模板和样式。缺字段时会列出缺项并暂停导入。创建后若同步中断，再次同步会复用已创建的类型。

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

## 三. 同步与验收

1. 打开 **工具 → 同步沙拉生词**，确认对话框显示的当前 Anki 用户。若要换用户，点 **切换用户…**，在 Anki 中打开目标用户，再重新打开同步对话框。
2. 在 Chrome 下拉列表中选择生词本所在的配置目录名，确认目标牌组。每次打开窗口时默认选中列表中的第一个普通牌组。可以手动改选其他普通牌组或子牌组。
3. 每次确认选择后点 **开始同步**。点 **取消** 不会写入笔记。首次同步会按日期从新到旧处理生词本里全部可读取的词条。同步期间保持当前用户打开。
4. 等待“已核对、新增、跳过”的统计提示。在 Anki 的 **浏览** 窗口输入以下查询，将 `英语::生词` 换成所选牌组的完整名称，打开一条结果检查单词、翻译和上下文。

   ```text
   deck:"英语::生词" note:"Saladict Word" tag:Saladict
   ```

5. 保持生词本和 Anki 内容不变，用相同选择再同步一次，预期新增为 0。

新增笔记使用 `Saladict Word` 笔记类型和 `Saladict` 标签。

去重范围覆盖当前用户所有牌组中的 `Saladict Word` 笔记。日期值相同，或单词去掉首尾空格并忽略大小写后相同，都会跳过。已有词条的释义修订不会覆盖原笔记。

插件在临时目录读取 Chrome 数据快照，经本机 AnkiConnect 的 `127.0.0.1:8765` 接口写入，每批最多 50 条。解码错误会在写入前中止。写入过程中失败时，已成功的批次可能已经保存，先查看统计和笔记内容，再按需重试。

## 四. 常见问题

| 现象 | 检查方法 |
| --- | --- |
| 找不到“同步沙拉生词” | 到 **工具 → 插件** 确认已安装并启用“沙拉生词同步”，然后重启 Anki |
| AnkiConnect 未就绪 | 检查插件是否启用、目标用户是否已打开。本版使用 API v6 和默认本地端口，未提供 API 密钥配置 |
| Anki 用户或牌组不匹配 | 通过 **文件 → 切换用户** 打开目标用户，重新打开同步对话框并选择该用户已有的普通牌组 |
| 找不到数据库或未读到生词 | 按第二节核对 Chrome 配置、扩展 ID 和已保存的词条 |
| 提示笔记类型或字段错误 | 在「工具 → 管理笔记类型」中核对 `Saladict Word` 的大小写和空格，按提示补齐字段后重试 |
| 未找到可加载插件依赖的 Python | 检查解释器架构和 vendor 中的 libzstd 动态库，macOS arm64 用 .dylib，Windows x64 用 .dll |
| 不支持的 Blink、V8 版本或标签 | 当前解码器支持 Blink 21、V8 15 和 16 的部分结构。反馈时附版本和错误提示即可，省略个人词条和数据库 |
| 写入核验失败 | 按提示中的笔记编号和字段在浏览器里核对。部分笔记可能已经写入，重复同步会跳过已有词条 |

## 五. 开发与验证

插件需要可独立执行的 CPython 3.9–3.14。macOS 使用 arm64，Windows 使用 x64。优先寻找 Anki 随附的解释器，Windows 还会检查 Python 注册表项和 PATH。若 Anki 仅提供嵌入式运行时，需要已有的兼容 python.exe。插件无需 Node.js 或额外 Python 包。

Windows 从 `%LOCALAPPDATA%\Google\Chrome\User Data` 枚举配置，使用字节范围锁防止重复运行。安装包内的 libzstd 1.5.7 按平台加载。Windows DLL 取自 [Zstandard 官方发布包](https://github.com/facebook/zstd/releases/tag/v1.5.7) 的 `zstd-v1.5.7-win64.zip`，DLL 的 SHA-256 为 `8f07e1112ed283e5cd2798833e9a3c32d8961381bc36da04af57a1b0ca9bd40b`。

在仓库根目录用对应平台的 CPython 执行以下两条命令。预检成功会打印 `ready`，测试使用模拟的 AnkiConnect。`sync.py` 仅支持运行时预检参数 `--check-runtime` 和插件内部调用参数 `--sync`。日常同步请只通过 **工具 → 同步沙拉生词** 操作。

```bash
python3 -ISB sync.py --check-runtime
python3 -ISB tests/test_sync.py
```

Windows 终端可将以上命令中的 `python3` 换成 `python.exe`。Windows 验收还需用独立测试用户和合成生词检查安装、配置、首次导入与重复同步。

macOS 已用合成数据在 CPython 3.9.6、3.10.21、3.11.16、3.12.14、3.13.4、3.13.17 和 3.14.7 上完成隔离回归，其中 3.13.17 来自 Anki 26.11 内置解释器。仓库中的 24 项测试覆盖动态库解压、互斥锁、Windows 路径、快照复制、基础卡与填空卡校验、批量报错提示、首次自动创建、已有类型复用、缺字段阻断、创建超时重试、手动选择、目录校验、查询缺失、写入内容不符及批次间切换用户或牌组。真实 Chrome 生词库及各版本 Anki 桌面安装仍待验证。

入口在 [__init__.py](__init__.py)，[reader.py](reader.py) 定位并复制数据库，[v8_decoder.py](v8_decoder.py) 解码词条，[sync.py](sync.py) 完成去重和写入核验。随包依赖的许可证见 [licenses](licenses/)。
