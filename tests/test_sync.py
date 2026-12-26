# SPDX-License-Identifier: AGPL-3.0-or-later
"""Run with python3 -ISB tests/test_sync.py in the source directory."""
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync


class RuntimeTests(unittest.TestCase):
    def test_zstd(self):
        import zstd
        frame = bytes.fromhex("28b52ffd200529000068656c6c6f")
        self.assertEqual(zstd.decompress(frame), b"hello")
        with self.assertRaises(ValueError):
            zstd.decompress(frame[:-1])

    def test_lock_and_retry(self):
        selection = ("测试", "Default", "AI")
        with tempfile.TemporaryDirectory() as tmp, patch.object(sync, "ROOT", Path(tmp)):
            with patch.object(sync, "sync_notes", side_effect=lambda *args: sync.main(*args)):
                with self.assertRaisesRegex(RuntimeError, "正在运行"):
                    sync.main(*selection)
            with patch.object(sync, "sync_notes") as worker:
                sync.main(*selection)
                worker.assert_called_once_with(*selection)

    def test_windows_root_and_invalid_profile(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, LOCALAPPDATA=tmp):
            with patch.object(sys, "platform", "win32"):
                self.assertEqual(sync.reader._chrome_root(), Path(tmp) / "Google/Chrome/User Data")
                for name in ("D:escape", ".. ", "Default."):
                    with self.assertRaises(ValueError):
                        sync.reader.validate_profile(name)

    def test_snapshot_skips_lock(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(sync.reader, "_chrome_root", return_value=Path(tmp)):
            database = Path(tmp) / "Default" / "IndexedDB" / sync.reader.DATABASE
            database.mkdir(parents=True)
            (database / "LOCK").touch()
            (database / "000001.log").touch()
            with patch.object(sync.reader.shutil, "copyfile", wraps=sync.reader.shutil.copyfile) as copy:
                self.assertEqual(sync.reader.read("Default"), [])
                self.assertEqual(copy.call_count, 1)
                self.assertEqual(copy.call_args.args[0].name, "000001.log")


class DecoderTests(unittest.TestCase):
    def record(self, version, body):
        return b"\x01\xff\x15\xfe" + bytes(12) + bytes([255, version]) + body

    def test_v8_word_versions(self):
        body = bytes.fromhex("6f220464617465490222047465787463042d4e87657b02")
        for version in (15, 16):
            raw = self.record(version, body)
            size = len(raw) - 1
            compressed = b"\x01\xff\x11\x02" + bytes([size, (size - 1) << 2]) + raw[1:]
            for record in (raw, compressed):
                with self.subTest(version=version, size=len(record)):
                    self.assertEqual(sync.decode_record(record), {"date": 1, "text": "中文"})

    def test_new_version_and_unsupported_buffers_fail_closed(self):
        for version, body in ((17, b"o"), (16, b"B\x00"), (16, b"V"), (16, b"o")):
            with self.subTest(version=version, body=body), self.assertRaises(ValueError):
                sync.decode_record(self.record(version, body))


class ApiTests(unittest.TestCase):
    def test_repeated_cloze_error_is_readable(self):
        errors = ["cannot create note for unknown reason"] * 50
        for error in (errors, str(errors)):
            with patch.object(sync, "build_opener") as opener:
                opener.return_value.open.return_value = io.StringIO(json.dumps({"error": error}))
                with self.assertRaisesRegex(RuntimeError, "填空模板") as raised:
                    sync.api("addNotes", notes=[])
                self.assertNotIn("unknown reason", str(raised.exception))


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.rows = [{"date": 1, "text": "example"}]
        self.notes = {}
        self.profile = "测试用户"
        self.deck = "英语::精读"
        self.target = (self.profile, "Profile 2", self.deck)
        self.writes = 0
        self.models = {"Basic": ["Front", "Back"], sync.model: list(sync.MODEL_FIELDS)}
        self.info = {"name": sync.model, "type": 0, "tmpls": [{"qfmt": "{{Text}}"}]}
        self.creations = []
        self.after_query = lambda: None
        self.after_create = lambda: None
        self.after_write = lambda: None
        for name, callback in (("words", self.read_words), ("api", self.api)):
            mock = patch.object(sync, name, callback)
            mock.start()
            self.addCleanup(mock.stop)

    def read_words(self, chrome_profile):
        self.assertEqual(chrome_profile, "Profile 2")
        return self.rows

    def api(self, action, **params):
        if action == "version":
            return 6
        if action == "getActiveProfile":
            return self.profile
        if action == "deckNames":
            return [self.deck]
        if action == "modelNames":
            self.after_query()
            return list(self.models)
        if action == "createModel":
            self.assertNotIn(params["modelName"], self.models)
            self.creations.append(params)
            self.models[params["modelName"]] = list(params["inOrderFields"])
            self.after_create()
            return {"name": params["modelName"]}
        if action == "modelFieldNames":
            return self.models[params["modelName"]]
        if action == "findModelsByName":
            self.assertEqual(params["modelNames"], [sync.model])
            return [self.info]
        if action == "findNotes":
            return list(self.notes)
        if action == "notesInfo":
            return [self.notes[i] for i in params["notes"] if self.notes[i]]
        self.assertEqual(action, "addNotes")
        self.writes += 1
        ids = []
        for note in params["notes"]:
            self.assertEqual(note["deckName"], "英语::精读")
            if self.info["type"] == 0:
                for value in note["fields"].values():
                    self.assertNotRegex(value, r"\{\{c\d+::")
            nid = len(self.notes) + 1
            fields = {k: {"value": v} for k, v in note["fields"].items()}
            self.notes[nid] = {"noteId": nid, "fields": fields}
            ids.append(nid)
        self.after_write()
        return ids

    def test_selected_deck_and_repeat(self):
        self.models[sync.model].append("Custom")
        sync.sync_notes(*self.target)
        sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 1)
        self.assertFalse(self.creations)

    def test_first_sync_creates_basic_model_once(self):
        del self.models[sync.model]
        sync.sync_notes(*self.target)
        sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 1)
        creation, = self.creations
        self.assertEqual(creation["modelName"], "Saladict Word")
        self.assertEqual(creation["inOrderFields"], list(self.notes[1]["fields"]))
        self.assertFalse(creation["isCloze"])
        card, = creation["cardTemplates"]
        self.assertIn("{{Text}}", card["Front"])
        self.assertIn("{{Translation}}", card["Back"])

    def test_basic_context_and_literal_cloze(self):
        self.rows[0].update(context="an example", note="{{c1::literal}}")
        sync.sync_notes(*self.target)
        fields = self.notes[1]["fields"]
        self.assertEqual(fields["ContextCloze"]["value"], "an example")
        self.assertEqual(sync.html.unescape(fields["Note"]["value"]), "{{c1::literal}}")

    def test_cloze_and_repeat(self):
        self.info.update(type=1, tmpls=[{"qfmt": "{{cloze:ContextCloze}}"}])
        self.rows[0]["context"] = "an example"
        sync.sync_notes(*self.target)
        sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 1)
        self.assertEqual(self.notes[1]["fields"]["ContextCloze"]["value"], "an {{c1::example}}")

    def test_unknown_or_incompatible_model_stops_writes(self):
        for kind in (1, 2, None):
            self.info["type"] = kind
            with self.assertRaises(RuntimeError):
                sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 0)

    def test_incomplete_model_blocks_import(self):
        self.models[sync.model].remove("ContextCloze")
        with self.assertRaisesRegex(RuntimeError, "ContextCloze"):
            sync.sync_notes(*self.target)
        self.assertFalse(self.creations)
        self.assertEqual(self.writes, 0)

    def test_invalid_or_ambiguous_names_block_creation(self):
        for name in (None, "saladict word", "Saladict Word "):
            self.models = {name: []}
            with self.assertRaises(RuntimeError):
                sync.sync_notes(*self.target)
        self.assertFalse(self.creations)
        self.assertEqual(self.writes, 0)

    def test_profile_switch_before_creation(self):
        del self.models[sync.model]
        self.after_query = lambda: setattr(self, "profile", "Other")
        with self.assertRaisesRegex(RuntimeError, "用户"):
            sync.sync_notes(*self.target)
        self.assertFalse(self.creations)
        self.assertEqual(self.writes, 0)

    def test_read_back_new_fields_before_adding_notes(self):
        del self.models[sync.model]
        self.after_create = lambda: self.models[sync.model].remove("Text")
        with self.assertRaisesRegex(RuntimeError, "Text"):
            sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 0)

    def test_timeout_after_creation_reuses_model_on_retry(self):
        def timeout():
            raise TimeoutError()

        del self.models[sync.model]
        self.after_create = timeout
        with self.assertRaisesRegex(RuntimeError, "创建"):
            sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 0)
        sync.sync_notes(*self.target)
        self.assertEqual(len(self.creations), 1)
        self.assertEqual(self.writes, 1)

    def test_deck_removed_during_creation(self):
        del self.models[sync.model]
        self.after_create = lambda: setattr(self, "deck", "Other")
        with self.assertRaisesRegex(RuntimeError, "牌组"):
            sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 0)

    def test_empty_source_skips_creation(self):
        del self.models[sync.model]
        self.rows = []
        with self.assertRaisesRegex(RuntimeError, "未读到生词"):
            sync.sync_notes(*self.target)
        self.assertFalse(self.creations)

    def test_removed_deck_stops_next_batch(self):
        self.rows = [{"date": i, "text": str(i)} for i in range(51)]
        self.after_write = lambda: setattr(self, "deck", "Other")
        with self.assertRaises(RuntimeError):
            sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 1)

    def test_profile_discovery(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(sync.reader, "_chrome_root", return_value=Path(tmp)):
            for profile in ("Default", "Profile 2"):
                (Path(tmp) / profile / "IndexedDB" / sync.reader.DATABASE).mkdir(parents=True)
            (Path(tmp) / "Profile 3").mkdir()
            if sys.platform != "win32":
                (Path(tmp) / "Link").symlink_to(Path(tmp) / "Default")
            self.assertEqual(sync.reader.available_profiles(), ["Default", "Profile 2"])
            for invalid in ("", "..", "../Default", "/tmp"):
                with self.assertRaises(ValueError):
                    sync.reader.read(invalid)

    def test_missing_note_blocks_writes(self):
        self.notes[1] = None
        with self.assertRaises(RuntimeError):
            sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 0)

    def test_same_date_does_not_prove_correct_write(self):
        def corrupt():
            self.notes[1]["fields"]["Text"]["value"] = "different"

        self.after_write = corrupt
        with self.assertRaisesRegex(RuntimeError, "核验失败"):
            sync.sync_notes(*self.target)

    def test_profile_switch_stops_next_batch(self):
        self.rows = [{"date": i, "text": str(i)} for i in range(51)]
        self.after_write = lambda: setattr(self, "profile", "Other")
        with self.assertRaises(RuntimeError):
            sync.sync_notes(*self.target)
        self.assertEqual(self.writes, 1)


if __name__ == "__main__":
    unittest.main()
