# syft-mcp

[![syft-mcp MCP server](https://mcprush.com/badge/syft-mcp/card.svg)](https://mcprush.com/to/syft-mcp?ref=badge)

Zero-dependency MCP server for Anchore Syft SBOM generation (CycloneDX/SPDX).

## Quickstart

```bash
pip install syft-mcp
syft-mcp           # stdio (default)
syft-mcp --http    # Streamable HTTP on 127.0.0.1:8000/mcp
```

## Tools (4)

- `syft_status` — Check syft binary availability
- `syft_sbom` — Generate an SBOM for an image or directory (supports dry_run)
- `syft_packages` — List detected packages from an image or directory (supports dry_run)
- `syft_convert` — Convert an SBOM file between CycloneDX, SPDX, and Syft JSON (supports dry_run)

## Environment Variables

- `SYFT_MCP_ALLOWED_ROOTS`: Optional path-separated allowed root directories
- `SYFT_MCP_BIN`: Optional path override for syft binary

<!-- mcp-name: io.github.YashkumarNavadiya/syft-mcp -->
