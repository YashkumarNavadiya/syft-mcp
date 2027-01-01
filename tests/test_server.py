import json
from syft_mcp.server import TOOLS, handle_rpc_request


def test_initialize_ping_and_tools():
    assert handle_rpc_request({"jsonrpc": "2.0", "id": 1, "method": "ping"})["result"] == {}
    assert len(handle_rpc_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]) == len(TOOLS)


def test_syft_dry_run():
    r = handle_rpc_request({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "syft_sbom", "arguments": {"target": "alpine:latest", "dry_run": True}}})
    d = json.loads(r["result"]["content"][0]["text"])
    assert d["dry_run"] is True and "syft" in d["command"]
