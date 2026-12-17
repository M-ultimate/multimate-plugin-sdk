<div align="center">

<img src=".github/assets/banner.svg" alt="M-Ultimate Eye of God — PLUGIN-SDK" width="100%">

<img alt="status v0.1-dev" src="https://img.shields.io/badge/status-v0.1--dev-00ff9c?style=for-the-badge&labelColor=0a0e14"> <img alt="licence Apache--2.0" src="https://img.shields.io/badge/licence-Apache--2.0-5fafff?style=for-the-badge&labelColor=0a0e14"> <img alt="lang Python" src="https://img.shields.io/badge/lang-Python-30363d?style=for-the-badge&labelColor=0a0e14&logo=python&logoColor=white"> <img alt="lang Rust_(M3)" src="https://img.shields.io/badge/lang-Rust_(M3)-30363d?style=for-the-badge&labelColor=0a0e14&logo=rust&logoColor=white"> <img alt="lang TypeScript_(M4)" src="https://img.shields.io/badge/lang-TypeScript_(M4)-30363d?style=for-the-badge&labelColor=0a0e14&logo=typescript&logoColor=white"> <a href="https://github.com/M-ultimate/multimate-plugin-sdk/actions"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/M-ultimate/multimate-plugin-sdk/ci.yml?branch=main&style=for-the-badge&labelColor=0a0e14&label=ci"></a>

**`multimate-plugin-sdk`** · Build, sign and verify plugins

</div>

---

```console
┌──(root㉿eog)-[~/multimate-plugin-sdk]
└─# multimate-plugin sign network.example.ping --key publisher.key
[+] manifest valid
[+] entrypoint sha256=4f1c…9a2e
[+] signed network.example.ping 0.1.0
[+] OK: signed by trusted key
```

## ⟦ about ⟧

Everything a third party needs to build a plugin without access to any private code.

## ⟦ features ⟧

| | |
|---|---|
| **`Scaffold`** | `init` creates a valid manifest and a WASM placeholder |
| **`Validate`** | Manifest checked against the contracts JSON Schema |
| **`Digest`** | SHA-256 of the entrypoint, path escape refused |
| **`Sign`** | Ed25519 over the canonical manifest |
| **`Verify`** | Against a trusted key only: re-signing with another key fails |

## ⟦ install ⟧

```bash
git clone https://github.com/M-ultimate/multimate-plugin-sdk && cd multimate-plugin-sdk/python
pip install -e ".[test]"
```

## ⟦ usage ⟧

**[+]** Create a publisher key

```bash
multimate-plugin keygen --out publisher
```

**[+]** Scaffold a plugin

```bash
multimate-plugin init network.example.ping
```

**[+]** Sign

```bash
multimate-plugin sign network.example.ping --key publisher.key
```

**[+]** Verify

```bash
multimate-plugin verify network.example.ping --pub publisher.pub
```

## ⟦ layout ⟧

```text
python/       multimate-plugin CLI and library
rust/         WASM bindings (M3)
typescript/   console extensions (M4)
```

> [!NOTE]
> The vendored manifest schema is compared with multimate-contracts on every CI run.

## ⟦ ecosystem ⟧

| repo | role | |
|---|---|---|
| 🟢 [`multimate-contracts`](https://github.com/M-ultimate/multimate-contracts) | Single source of truth for every interface |  |
| 🟢 [`multimate-core`](https://github.com/M-ultimate/multimate-core) | Control plane: PKI, mTLS, RBAC, hash-chained audit |  |
| 🟢 [`multimate-agent`](https://github.com/M-ultimate/multimate-agent) | Zero-shell Linux agent over mutual TLS |  |
| 🟢 [`multimate-collector`](https://github.com/M-ultimate/multimate-collector) | Agentless SNMPv3, Syslog and LLDP collection |  |
| 🟢 [`multimate-console`](https://github.com/M-ultimate/multimate-console) | Web command center |  |
| 🟢 [`multimate-cli`](https://github.com/M-ultimate/multimate-cli) | Command line for operators |  |
| 🟢 [`multimate-plugin-sdk`](https://github.com/M-ultimate/multimate-plugin-sdk) | Build, sign and verify plugins |  ◀ you are here |
| 🟢 [`multimate-plugins-community`](https://github.com/M-ultimate/multimate-plugins-community) | Community plugins and examples |  |
| 🟢 [`multimate-docs`](https://github.com/M-ultimate/multimate-docs) | Specification, decisions, diagrams |  |
| 🟢 [`multimate-deployment`](https://github.com/M-ultimate/multimate-deployment) | Install, lab and end-to-end test |  |

## ⟦ responsible use ⟧

> [!WARNING]
> M-Ultimate Eye of God is a **governance and administration platform for infrastructure you own or are explicitly authorised to manage**. Discovery only targets declared ranges, every action is authenticated, approved and recorded in a hash-chained audit log. Using it against systems without authorisation is illegal and outside the scope of this project.

## ⟦ contribute ⟧

```text
[1] read CONTRIBUTING.md        [2] make check must pass
[3] sign the CLA (bot asks)    [4] security issues → SECURITY.md, never public issues
```

<div align="center">

<sub><code>M-ULTIMATE // EYE OF GOD</code> · Apache-2.0 · <a href="https://github.com/M-ultimate">github.com/M-ultimate</a></sub>

</div>
