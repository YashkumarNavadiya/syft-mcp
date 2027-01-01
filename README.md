# syft-mcp

[![PyPI](https://img.shields.io/pypi/v/syft-mcp.svg)](https://pypi.org/project/syft-mcp/) [![CI](https://github.com/YashkumarNavadiya/syft-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/YashkumarNavadiya/syft-mcp/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![MCP Registry](https://img.shields.io/badge/MCP_Registry-Published-38bdf8.svg)](https://registry.modelcontextprotocol.io/)

Zero-dependency MCP server for Anchore Syft SBOM generation (CycloneDX/SPDX).

## Highlights

- **Zero runtime dependencies** — pure Python standard library (`urllib`, `json`, `subprocess`, `ssl`), minimal supply-chain footprint.
- **Token-efficient output** — compact structured JSON responses designed to conserve LLM context.
- **Dual transport** — `stdio` (default for desktop clients) and `--http` (Streamable HTTP on `127.0.0.1:8000/mcp`).

## Quickstart & Client Configuration

### Claude Desktop / Cursor / VS Code (`uvx`)

```json
{
  "mcpServers": {
    "syft": {
      "command": "uvx",
      "args": [
        "syft-mcp"
      ],
      "env": {
        "SYFT_MCP_ALLOWED_ROOTS": "your-syft-mcp-allowed-roots",
        "SYFT_MCP_BIN": "your-syft-mcp-bin"
      }
    }
  }
}
```

### CLI Usage (`pip` / `pipx`)

```bash
pip install syft-mcp
syft-mcp           # stdio (default)
syft-mcp --http    # Streamable HTTP on 127.0.0.1:8000/mcp
```

## Tools (4)

| Tool | Description | Parameters |
|---|---|---|
| `syft_status` | Check syft binary availability | — |
| `syft_sbom` | Generate an SBOM for an image or directory (supports dry_run) | `target`*, `format`, `dry_run` |
| `syft_packages` | List detected packages from an image or directory (supports dry_run) | `target`*, `dry_run` |
| `syft_convert` | Convert an SBOM file between CycloneDX, SPDX, and Syft JSON (supports dry_run) | `input_path`*, `format`*, `dry_run` |

*Parameters marked with `*` are required.*

## Environment Variables

| Variable | Required | Secret | Description |
|---|---|---|---|
| `SYFT_MCP_ALLOWED_ROOTS` | No | No | Optional path-separated allowed root directories |
| `SYFT_MCP_BIN` | No | No | Optional path override for syft binary |

## Security & License

- Scanned with `bandit` and tested with `pytest` on every commit via GitHub Actions CI.
- Dependabot vulnerability alerts and automated security updates enabled.
- **License:** MIT — see [LICENSE](LICENSE).

<!-- mcp-name: io.github.YashkumarNavadiya/syft-mcp -->
