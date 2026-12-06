import tempfile
import unittest
from pathlib import Path
from unittest import mock

import mcp_server


def request(method, params=None, req_id=1):
    return {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}


class ProtocolChecks(unittest.TestCase):
    def test_initialize_names_the_server(self):
        response = mcp_server.handle(request("initialize"))
        self.assertEqual(response["result"]["serverInfo"]["name"], "follow")
        self.assertIn("tools", response["result"]["capabilities"])

    def test_tools_are_listed(self):
        tools = mcp_server.handle(request("tools/list"))["result"]["tools"]
        self.assertEqual([t["name"] for t in tools],
                         ["follow_intake", "follow_review", "follow_track"])
        for tool in tools:
            self.assertIn("inputSchema", tool)

    def test_unknown_method_is_an_error(self):
        response = mcp_server.handle(request("nope"))
        self.assertEqual(response["error"]["code"], -32601)

    def test_notification_returns_nothing(self):
        self.assertIsNone(mcp_server.handle(
            {"jsonrpc": "2.0", "method": "notifications/initialized"}))

    def test_failed_tool_call_is_marked_as_error(self):
        response = mcp_server.handle(request(
            "tools/call", {"name": "follow_intake", "arguments": {"project": "/finns/inte"}}))
        self.assertTrue(response["result"]["isError"])

    def test_successful_tool_call_is_not_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            response = mcp_server.handle(request(
                "tools/call", {"name": "follow_intake", "arguments": {"project": tmp}}))
            self.assertNotIn("isError", response["result"])


class IntakeChecks(unittest.TestCase):
    def test_intake_requires_an_existing_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "finns-inte"
            text, ok = mcp_server.call_tool("follow_intake", {"project": str(missing)})
            self.assertFalse(ok)
            self.assertIn("ingen mapp", text)
            self.assertFalse(missing.exists())

    def test_intake_is_written_where_track_reads_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "README.md").write_text(
                "# Projekt\n\nVar lagras data? Lokalt under ~/.local/share, "
                "bara användaren kan komma åt dem.\n", encoding="utf-8")
            text, ok = mcp_server.call_tool("follow_intake", {"project": str(folder)})
            self.assertTrue(ok)
            self.assertIn("follow/intake.md", text)
            self.assertTrue((folder / "follow" / "intake.md").exists())

    def test_intake_never_overwrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            intake = folder / "follow" / "intake.md"
            intake.parent.mkdir()
            intake.write_text("befintlig", encoding="utf-8")
            text, ok = mcp_server.call_tool("follow_intake", {"project": str(folder)})
            self.assertFalse(ok)
            self.assertIn("finns redan", text)
            self.assertEqual(intake.read_text(encoding="utf-8"), "befintlig")

    def test_ai_intake_passes_provider_and_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "README.md").write_text("text", encoding="utf-8")
            with mock.patch.object(mcp_server.f, "survey_ai", return_value=[]) as ai:
                _, ok = mcp_server.call_tool(
                    "follow_intake",
                    {"project": str(folder), "ai": True, "provider": "subq", "model": "m"})
            self.assertTrue(ok)
            ai.assert_called_once_with(folder.resolve(), folder.name, "subq", "m")

    def test_ai_intake_failure_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "README.md").write_text("text", encoding="utf-8")
            with mock.patch.object(mcp_server.f, "survey_ai",
                                   side_effect=ValueError("ingen modell")):
                text, ok = mcp_server.call_tool(
                    "follow_intake", {"project": str(folder), "ai": True})
            self.assertFalse(ok)
            self.assertIn("ingen modell", text)
            self.assertFalse((folder / "follow" / "intake.md").exists())

    def test_unknown_tool(self):
        text, ok = mcp_server.call_tool("nope", {})
        self.assertFalse(ok)
        self.assertIn("okänt verktyg", text)


if __name__ == "__main__":
    unittest.main()
