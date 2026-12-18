"""Session MCP capacity keeps editor connections without removing validation."""
import pytest

from gateway.session_local_mcp import validate_servers
from persistence.core.errors import AuthorityRefusal


def servers(count):
    return [{"name": f"sample-{i}", "command": "node", "args": [], "env": []}
            for i in range(count)]


def test_accepts_large_editor_catalog_and_retains_count_limit():
    validate_servers(servers(25))
    validate_servers(servers(64))
    with pytest.raises(AuthorityRefusal):
        validate_servers(servers(65))


def test_retains_payload_and_spec_validation():
    huge = servers(1)
    huge[0]["args"] = ["x" * 65536]
    for invalid in (huge, servers(1) * 2, [{"name": "sample", "type": "invalid"}]):
        with pytest.raises(AuthorityRefusal):
            validate_servers(invalid)
