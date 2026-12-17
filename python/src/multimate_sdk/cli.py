"""multimate-plugin: command line for plugin authors."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from . import manifest as m


def _keygen(a: argparse.Namespace) -> None:
    priv, pub = m.generate_key()
    key_path, pub_path = Path(f"{a.out}.key"), Path(f"{a.out}.pub")
    fd = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(priv)
    pub_path.write_bytes(pub + b"\n")
    print(f"private key: {key_path} (keep it secret)\npublic key:  {pub_path} -> {pub.decode()}")


def _init(a: argparse.Namespace) -> None:
    d = Path(a.dir or a.plugin_id)
    d.mkdir(parents=True, exist_ok=False)
    m.save(d, m.template(a.plugin_id))
    (d / "plugin.wasm").write_bytes(b"\0asm\x01\0\0\0")  # empty module placeholder
    print(f"created {d}/manifest.json; edit it, build plugin.wasm, then `multimate-plugin sign {d}`")


def _validate(a: argparse.Namespace) -> None:
    m.validate(m.load(a.dir))
    print("manifest valid")


def _sign(a: argparse.Namespace) -> None:
    out = m.sign(a.dir, Path(a.key).read_bytes())
    print(f"signed {out['pluginId']} {out['version']} sha256={out['sha256'][:16]}...")


def _verify(a: argparse.Namespace) -> None:
    out = m.verify(a.dir, Path(a.pub).read_text().strip())
    print(f"OK: {out['pluginId']} {out['version']} signed by trusted key")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="multimate-plugin")
    s = p.add_subparsers(dest="cmd", required=True)
    k = s.add_parser("keygen", help="create an Ed25519 publisher key")
    k.add_argument("--out", default="publisher")
    k.set_defaults(func=_keygen)
    i = s.add_parser("init", help="scaffold a plugin")
    i.add_argument("plugin_id")
    i.add_argument("--dir")
    i.set_defaults(func=_init)
    v = s.add_parser("validate", help="check the manifest against the schema")
    v.add_argument("dir")
    v.set_defaults(func=_validate)
    g = s.add_parser("sign", help="fill digest and sign the manifest")
    g.add_argument("dir")
    g.add_argument("--key", required=True)
    g.set_defaults(func=_sign)
    c = s.add_parser("verify", help="verify against a trusted publisher key")
    c.add_argument("dir")
    c.add_argument("--pub", required=True)
    c.set_defaults(func=_verify)
    a = p.parse_args(argv)
    try:
        a.func(a)
    except (m.ManifestError, m.SignatureError, FileExistsError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
