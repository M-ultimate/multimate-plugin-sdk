"""Plugin manifest: validation, canonical form, digest and Ed25519 signature.

The canonical form is what gets signed: the manifest JSON without its
``signature`` field, keys sorted, no insignificant whitespace, UTF-8.
The Rust server uses the same rule (see server plugin installer, milestone M3).
"""

from __future__ import annotations

import base64
import hashlib
import json
from importlib import resources
from pathlib import Path
from typing import Any

import jsonschema
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

MANIFEST_FILE = "manifest.json"


class ManifestError(ValueError):
    """Manifest is invalid. Mirrors error code MU-PLG-001."""


class SignatureError(ValueError):
    """Signature missing or invalid. Mirrors error code MU-PLG-002."""


def _schema() -> dict[str, Any]:
    # Vendored copy of multimate-contracts/schemas/plugin-manifest.v1.json.
    # CI fails if it drifts from the contracts version named in CONTRACTS_VERSION.
    text = resources.files("multimate_sdk").joinpath("schemas/plugin-manifest.v1.json").read_text()
    return json.loads(text)


def load(plugin_dir: str | Path) -> dict[str, Any]:
    path = Path(plugin_dir) / MANIFEST_FILE
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise ManifestError(f"{path} not found") from e
    except json.JSONDecodeError as e:
        raise ManifestError(f"{path}: {e}") from e


def save(plugin_dir: str | Path, manifest: dict[str, Any]) -> None:
    path = Path(plugin_dir) / MANIFEST_FILE
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def validate(manifest: dict[str, Any]) -> None:
    """Raises ManifestError listing every schema violation."""
    validator = jsonschema.Draft202012Validator(_schema())
    errors = sorted(validator.iter_errors(manifest), key=lambda e: list(e.absolute_path))
    if errors:
        lines = [f"- {'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in errors]
        raise ManifestError("manifest invalid:\n" + "\n".join(lines))
    if "*" in " ".join(manifest.get("permissions", [])):
        raise ManifestError("wildcard permissions are not allowed in plugins")


def canonical_bytes(manifest: dict[str, Any]) -> bytes:
    body = {k: v for k, v in manifest.items() if k != "signature"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def entrypoint_digest(plugin_dir: str | Path, manifest: dict[str, Any]) -> str:
    root = Path(plugin_dir).resolve()
    entry = (root / manifest["entrypoint"]).resolve()
    if root not in entry.parents:
        raise ManifestError("entrypoint must be inside the plugin directory")
    return hashlib.sha256(entry.read_bytes()).hexdigest()


def generate_key() -> tuple[bytes, bytes]:
    """Returns (private_key_pem, public_key_base64)."""
    key = Ed25519PrivateKey.generate()
    pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    pub = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    return pem, base64.b64encode(pub)


def sign(plugin_dir: str | Path, private_key_pem: bytes) -> dict[str, Any]:
    """Validates, fills sha256 and publisher.publicKey, signs, saves. Returns the manifest."""
    manifest = load(plugin_dir)
    manifest.pop("signature", None)
    key = serialization.load_pem_private_key(private_key_pem, password=None)
    if not isinstance(key, Ed25519PrivateKey):
        raise SignatureError("publisher key must be Ed25519")
    pub = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    manifest.setdefault("publisher", {})["publicKey"] = base64.b64encode(pub).decode()
    manifest["sha256"] = entrypoint_digest(plugin_dir, manifest)
    validate(manifest)
    manifest["signature"] = base64.b64encode(key.sign(canonical_bytes(manifest))).decode()
    save(plugin_dir, manifest)
    return manifest


def verify(plugin_dir: str | Path, trusted_public_key_b64: str | bytes) -> dict[str, Any]:
    """Checks schema, entrypoint digest and signature against a TRUSTED key.

    The key embedded in the manifest is informational only: trusting it would
    let anyone re-sign a modified plugin.
    """
    manifest = load(plugin_dir)
    validate(manifest)
    sig = manifest.get("signature")
    if not sig:
        raise SignatureError("manifest is not signed")
    if manifest.get("sha256") != entrypoint_digest(plugin_dir, manifest):
        raise SignatureError("entrypoint does not match the signed digest")
    pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(trusted_public_key_b64))
    try:
        pub.verify(base64.b64decode(sig), canonical_bytes(manifest))
    except InvalidSignature as e:
        raise SignatureError("signature does not match the trusted publisher key") from e
    return manifest


def template(plugin_id: str, name: str | None = None) -> dict[str, Any]:
    return {
        "manifestVersion": "1",
        "pluginId": plugin_id,
        "name": name or plugin_id,
        "version": "0.1.0",
        "pluginType": "network-connector",
        "publisher": {"name": "Your name", "id": "your-publisher-id"},
        "runtime": {"type": "wasm", "apiVersion": "multimate.plugin/v1"},
        "compatibility": {"core": ">=0.1.0 <0.2.0", "platforms": ["linux"]},
        "capabilities": ["asset.read"],
        "permissions": ["asset.read"],
        "entrypoint": "plugin.wasm",
        "license": "Apache-2.0",
        "riskLevel": 0,
        "rollback": {"supported": True},
    }
