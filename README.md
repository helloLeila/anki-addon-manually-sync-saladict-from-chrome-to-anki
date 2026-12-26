# Anki Add-on: Manually Sync Saladict Vocabulary from Chrome to Anki

**English** · [简体中文](./README.zh-CN.md)

This **Anki desktop add-on** turns words saved in Saladict for Chrome into flashcards with definitions, original sentences and notes.

**Start each sync manually and keep Anki open until it finishes.** You can save words in Chrome while Anki is closed. When you’re ready, open Anki Desktop on the same computer, choose **Tools → 同步沙拉生词**, confirm the Chrome profile and deck, then click **开始同步** (Start sync). Leaving Anki open alone won’t import new words.

**[Download the add-on (.ankiaddon)](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/download/v20261226.6/saladict-sync-20261226.6.ankiaddon)** · [Latest release](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/latest) · [Installation](#install) · [First sync](#first-sync) · [Troubleshooting](#help)

Imagine you come across this sentence in a paper.

> The results were **robust** across different datasets.

What stayed consistent when the researchers changed datasets? Select `robust` in Chrome, look it up in Saladict and save the meaning that fits here along with the sentence. Then keep reading.

When you finish reading, open **Tools → 同步沙拉生词** in Anki, select a deck and click **开始同步**. The next time Anki shows you *robust*, try to recall what the authors were describing before you turn the card over. Check the definition and the original sentence, then rate your recall so Anki can schedule your next review.

**Already have Anki and AnkiConnect?** Open **Tools → Add-ons → Install from file**, select the downloaded `.ankiaddon` and restart Anki. If you have a ZIP or Git clone, follow the [manual installation steps](#manual-installation-from-a-zip-or-git-clone).

Apple Silicon Macs and Windows x64 (beta) use the same file. Windows desktop installation and live imports still need verification. Intel Macs, Windows on ARM, 32-bit Windows and Linux are unsupported.

**The first sync reads the entire Saladict word list for the Chrome profile you select.** Notes may include personal annotations, source sentences, page titles and full URLs, including query parameters. If you sync your Anki collection to AnkiWeb, those fields can travel with it.

## 1. Save a word in Chrome

1. Open [Saladict in the Chrome Web Store](https://chromewebstore.google.com/detail/cdonnmffkdaoajfknoeeecmchibpmkmg) in the profile you use for reading. Click **Add to Chrome → Add extension**. Open the extensions menu and pin Saladict.
2. Select `robust` in the sentence above and open the lookup panel. You can also click the toolbar icon and type the word.
3. Click the heart to save the word. Check the definition and sentence in the editor, then save. Open Saladict’s vocabulary list from the extension’s context menu and check that `robust` is there. Lookup history alone does not count. [Saladict manual](https://saladict.crimx.com/manual)
4. If you use several profiles, open `chrome://version` in this window. Note the last folder of **Profile Path**, such as `Default` or `Profile 2`.

<a id="install"></a>

## 2. Install Anki and both add-ons

1. Download [Anki Desktop](https://apps.ankiweb.net/#download). On [macOS](https://docs.ankiweb.net/manual/platform/mac/installing), open the DMG and drag Anki to Applications. On [Windows](https://docs.ankiweb.net/manual/platform/windows/installing), run the x64 installer. Open Anki, complete the first launch and select a profile.
2. Use an existing regular deck or choose **Create Deck**. Enter `English::Vocabulary` to create a subdeck called Vocabulary under English.
3. Install [AnkiConnect](https://ankiweb.net/shared/info/2055492159) through **Tools → Add-ons → Get Add-ons**. Enter `2055492159` and confirm. This code is for AnkiConnect only.
4. Download the `.ankiaddon` file under **Assets** on the [latest release page](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases/latest). In **Tools → Add-ons → Install from file**, select the file as downloaded. Leave it compressed.
5. Make sure both AnkiConnect and **沙拉生词同步** are enabled. Quit Anki completely (⌘Q on macOS), reopen it and look for **Tools → 同步沙拉生词**. The add-on’s own controls are in Chinese. Choose **取消** (Cancel) to check the dialog without importing anything.

### Manual installation from a ZIP or Git clone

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

Check that `addons21/leila_saladict_sync/__init__.py` exists directly at this path. An extra `anki-addon-manually-sync-saladict-from-chrome-to-anki-main` folder prevents loading. Reopen Anki and check the Tools menu.

<a id="first-sync"></a>

## 3. Import and review your cards

Open **Tools → 同步沙拉生词**. The main toolbar’s Sync button handles Anki’s own collection sync.

<img src="docs/images/anki-tools.png" width="285" alt="Anki Tools menu with 同步沙拉生词 highlighted at the bottom">

| Control | What to select |
| --- | --- |
| Anki 用户 | The active Anki profile. To change it, click **切换用户…** (Switch Profile), select the profile and reopen the dialog. |
| Chrome 配置 | Select the folder name from `chrome://version`. A single available profile is selected automatically. |
| 目标牌组 | The first regular deck is selected each time. Choose `English::Vocabulary` if you created it above. |

<img src="docs/images/sync-dialog.png" width="449" alt="Sync dialog with Chrome profile Default and target deck AI">

The screenshot shows `Default` and `AI`. Select the Chrome profile where you saved the word and the deck you want to study.

Click **开始同步** (Start sync). **Keep Anki running with the same profile open until you see the import summary.** The add-on reads the newest entries first and creates the `Saladict Word` note type if needed.

<img src="docs/images/anki-deck.png" width="705" alt="Anki deck list showing 8 under New for the AI deck">

Open **Decks** and find the deck you selected. Here, Anki shows 8 new cards in `AI`. Click the deck to start studying. For the number of notes added by this sync, check **新增** in the completion message.

If `robust` is your only saved word and is new to this profile, expect **已核对 1 条，新增 1 条，跳过 0 条** (1 checked, 1 added, 0 skipped). Open **Browse**, paste the search below and press Enter. Substitute your actual deck name.

```text
deck:"English::Vocabulary" note:"Saladict Word" tag:Saladict
```

Select the note and click **Preview**. Check the word on the front and the definition and sentence on the back. Repeat the import with the same data and expect **新增 0 条** (0 added).

Run the same command from Tools after each reading session. The add-on skips entries that match an existing date value or a word after trimming whitespace and ignoring case. This applies across all decks in the current profile for this note type. To find a word saved elsewhere, search for `note:"Saladict Word" tag:Saladict`. Editing or deleting a word in Saladict leaves the existing Anki note intact.

<a id="help"></a>

## 4. Troubleshooting and updates

| Problem | What to check |
| --- | --- |
| Missing download or menu item | Find the `.ankiaddon` under [Releases](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/releases), enable it in **Tools → Add-ons** and restart Anki. |
| Start button disabled | Select a Chrome profile and a regular deck. Create a deck if needed and reopen the dialog. |
| No saved words found | Check the folder in `chrome://version`, the word list and the extension ID `cdonnmffkdaoajfknoeeecmchibpmkmg` in `chrome://extensions`. |
| AnkiConnect unavailable | Enable AnkiConnect and open your profile. The add-on uses API v6 at `127.0.0.1:8765` and has no API key setting. |
| Profile or deck mismatch | Use **File → Switch Profile**, then reopen the dialog and reselect the deck. |
| Note type or fields missing | Check capitalization and required fields in **Tools → Manage Note Types**. |
| Python unavailable | Check the interpreter architecture and the bundled libzstd DLL or dylib. See the runtime requirements below. |
| Unknown Blink or V8 format | The decoder handles a subset of Blink 21 and V8 15–16. Report the version and error message without sharing private records. |
| Verification failed | Look up the note ID and field in Anki’s Browse window. Earlier batches may already be saved. Retry after checking the notes. |

To update, wait for the current import to finish and install the latest release file. Worker changes apply on the next sync. Restart Anki to load menu changes. Pulling changes into a separate Git clone only updates that clone.

## 5. Customize the note type and templates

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

## 6. Build and test

### Build from source

With Git installed, run these commands in a terminal or PowerShell. If you already have a clone, open its root directory instead.

```bash
git clone https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki.git
cd anki-addon-manually-sync-saladict-from-chrome-to-anki
```

Run the following command from the folder containing `__init__.py` and `manifest.json`.

```bash
git archive --format=zip --output=../saladict-sync-20261226.6.ankiaddon HEAD -- __init__.py manifest.json reader.py sync.py v8_decoder.py vendor licenses LICENSE
```

The output appears one directory above the repository. Running the command again replaces that file. It packages committed files from `HEAD`, including licenses. The add-on entry point must be at the root of the archive. [Anki packaging guide](https://docs.ankiweb.net/addons/sharing)

### Runtime and storage

The worker needs an independently executable CPython 3.9–3.14 interpreter matching the platform. It checks Anki’s bundled runtime first. Windows also checks Python registry entries and PATH. If Anki provides only an embedded runtime, a compatible standalone interpreter is required. Node.js and additional Python packages are unnecessary.

On Windows, the add-on looks for profiles in `%LOCALAPPDATA%\Google\Chrome\User Data` and uses a byte-range lock to prevent concurrent imports. The bundled [Zstandard 1.5.7](https://github.com/facebook/zstd/releases/tag/v1.5.7) Windows DLL comes from `zstd-v1.5.7-win64.zip`. Its SHA-256 is `8f07e1112ed283e5cd2798833e9a3c32d8961381bc36da04af57a1b0ca9bd40b`.

The add-on copies Saladict record files to a temporary folder, removes the copy after reading and writes through local AnkiConnect in batches of up to 50. A decoding error stops the import before writes. A later failure can leave completed batches in Anki.

### Run isolated checks

From the repository root, run the following commands. On Windows, use `python.exe` in place of `python3`. The preflight prints `ready` on success. The tests use synthetic data and mock AnkiConnect. Start normal imports from the Tools menu. The worker’s `--sync` option is for internal use.

```bash
python3 -ISB sync.py --check-runtime
python3 -ISB tests/test_sync.py
```

[CI results](https://github.com/helloLeila/anki-addon-manually-sync-saladict-from-chrome-to-anki/actions/runs/51935249732) cover Windows Server 2025 x64 with CPython 3.10–3.14 and macOS 15 with CPython 3.13–3.14. Windows Python 3.9 remains untested. Local macOS checks also passed on 3.9.6, 3.10.21, 3.11.16, 3.12.14, 3.13.4, Anki’s 3.13.17 and 3.14.7. The 24 tests cover decompression, locking, profile paths, decoding, note creation, retries and write verification. Live Chrome data and end-to-end desktop installation still need verification.

[Menu](./__init__.py) · [Chrome reader](reader.py) · [V8 decoder](v8_decoder.py) · [Sync and verification](sync.py)

## 7. License

Original project code is licensed under the [GNU Affero General Public License, version 3 or later](LICENSE) (`AGPL-3.0-or-later`). Bundled [dfindexeddb](licenses/dfindexeddb-20260210/LICENSE) and [libzstd](licenses/libzstd-1.5.7/LICENSE) retain their Apache-2.0 and BSD licenses respectively.
