# multimate-plugin-sdk

Everything a third party needs to build a plugin for **M-Ultimate Eye of God** without access to
any private code.

| Path | Status | Content |
|---|---|---|
| `python/` | v0.1 | `multimate-plugin` CLI: scaffold, validate the manifest, compute the entrypoint digest, Ed25519 sign and verify |
| `rust/` | M3 | WASM plugin bindings generated from `multimate-contracts/wit` |
| `typescript/` | M4 | Console extension types |

```bash
cd python && pip install -e ".[test]"
multimate-plugin keygen --out publisher
multimate-plugin init network.example.ping
multimate-plugin sign network.example.ping --key publisher.key
multimate-plugin verify network.example.ping --pub publisher.pub
```

Verification always uses a **trusted** publisher key: the key embedded in a manifest is never
trusted, so re-signing a modified plugin with another key fails. Licence: Apache-2.0.
