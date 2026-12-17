import json

import pytest

from multimate_sdk import manifest as m
from multimate_sdk.cli import main


@pytest.fixture
def plugin(tmp_path):
    d = tmp_path / "p"
    d.mkdir()
    m.save(d, m.template("network.example.ping"))
    (d / "plugin.wasm").write_bytes(b"\0asm\x01\0\0\0")
    return d


@pytest.fixture
def keys():
    priv, pub = m.generate_key()
    return priv, pub.decode()


def test_template_is_valid(plugin):
    m.validate(m.load(plugin))


def test_schema_errors_are_listed(plugin):
    bad = m.load(plugin) | {"version": "1.0", "pluginId": "NoDots"}
    with pytest.raises(m.ManifestError) as e:
        m.validate(bad)
    assert "version" in str(e.value) and "pluginId" in str(e.value)


def test_native_runtime_requires_risk_5(plugin):
    bad = m.load(plugin)
    bad["runtime"]["type"] = "native"
    with pytest.raises(m.ManifestError):
        m.validate(bad)
    bad["riskLevel"] = 5
    m.validate(bad)


def test_wildcard_permission_refused(plugin):
    bad = m.load(plugin) | {"permissions": ["asset.*"]}
    with pytest.raises(m.ManifestError):
        m.validate(bad)


def test_sign_then_verify(plugin, keys):
    priv, pub = keys
    m.sign(plugin, priv)
    assert m.verify(plugin, pub)["pluginId"] == "network.example.ping"


def test_tampered_manifest_fails(plugin, keys):
    priv, pub = keys
    signed = m.sign(plugin, priv)
    signed["permissions"].append("network.configure")
    m.save(plugin, signed)
    with pytest.raises(m.SignatureError):
        m.verify(plugin, pub)


def test_tampered_entrypoint_fails(plugin, keys):
    priv, pub = keys
    m.sign(plugin, priv)
    (plugin / "plugin.wasm").write_bytes(b"\0asm\x01\0\0\0evil")
    with pytest.raises(m.SignatureError, match="digest"):
        m.verify(plugin, pub)


def test_attacker_resign_with_own_key_fails(plugin, keys):
    priv, pub = keys
    m.sign(plugin, priv)
    attacker_priv, _ = m.generate_key()
    m.sign(plugin, attacker_priv)  # embeds attacker key in the manifest
    with pytest.raises(m.SignatureError):
        m.verify(plugin, pub)  # trusted key is the real publisher's


def test_entrypoint_cannot_escape(plugin, keys):
    data = m.load(plugin) | {"entrypoint": "../../etc/passwd"}
    m.save(plugin, data)
    with pytest.raises(m.ManifestError, match="inside"):
        m.sign(plugin, keys[0])


def test_canonical_form_ignores_order_and_signature():
    a = {"b": 1, "a": {"y": 2, "x": 1}, "signature": "zzz"}
    b = {"a": {"x": 1, "y": 2}, "b": 1}
    assert m.canonical_bytes(a) == m.canonical_bytes(b)


def test_cli_round_trip(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert main(["keygen", "--out", "pub"]) == 0
    assert oct((tmp_path / "pub.key").stat().st_mode & 0o777) == "0o600"
    assert main(["init", "network.example.cli"]) == 0
    assert main(["sign", "network.example.cli", "--key", "pub.key"]) == 0
    assert main(["verify", "network.example.cli", "--pub", "pub.pub"]) == 0
    data = json.loads((tmp_path / "network.example.cli" / "manifest.json").read_text())
    assert len(data["sha256"]) == 64 and data["signature"]
