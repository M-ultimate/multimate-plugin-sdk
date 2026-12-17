<div align="center">

<img src=".github/assets/banner.svg" alt="M-Ultimate Eye of God — PLUGIN-SDK" width="100%">

<img alt="status: v0.1-dev" src="https://img.shields.io/badge/status-v0.1--dev-00ff9c?style=for-the-badge&labelColor=0a0e14"> <img alt="licence: Apache-2.0" src="https://img.shields.io/badge/licence-Apache--2.0-5fafff?style=for-the-badge&labelColor=0a0e14"> <img alt="lang: Python" src="https://img.shields.io/badge/lang-Python-30363d?style=for-the-badge&labelColor=0a0e14&logo=python&logoColor=white"> <a href="https://github.com/M-ultimate/multimate-plugin-sdk/actions"><img alt="ci" src="https://img.shields.io/github/actions/workflow/status/M-ultimate/multimate-plugin-sdk/ci.yml?branch=main&style=for-the-badge&labelColor=0a0e14&label=ci"></a>

</div>

# multimate-plugin-sdk

multimate-plugin-sdk gives third parties everything needed to build a plugin without access to any private code: scaffold a manifest, validate it against the contracts schema, compute the entrypoint digest, sign with Ed25519 and verify against a trusted publisher key. Rust (WASM) and TypeScript bindings follow in milestones M3 and M4.

- [Homepage](https://github.com/M-ultimate) | [Source Code Repository](https://github.com/M-ultimate/multimate-plugin-sdk) | [Documentation](https://github.com/M-ultimate/multimate-docs) | [Issues](https://github.com/M-ultimate/multimate-plugin-sdk/issues) | [Edit this page](https://github.com/M-ultimate/multimate-docs/blob/main/tools/readme_kit.py)

## Packages & Binaries

- [multimate-plugin](#multimate-plugin)
  - [multimate-plugin](#multimate-plugin-1)

---

## multimate-plugin

Plugin author tooling: init, validate, sign, verify.

**Installed size:** `60 KB`  
**How to install:**

```bash
git clone https://github.com/M-ultimate/multimate-plugin-sdk
cd multimate-plugin-sdk/python && pip install .
```

<details>
<summary><b>Dependencies:</b></summary>

- python3 (>= 3.10)
- python3-jsonschema
- python3-cryptography

</details>

### multimate-plugin

M-Ultimate plugin SDK

```console
root@kali:~# multimate-plugin -h
usage: multimate-plugin [-h] {keygen,init,validate,sign,verify} ...

positional arguments:
  {keygen,init,validate,sign,verify}
    keygen              create an Ed25519 publisher key
    init                scaffold a plugin
    validate            check the manifest against the schema
    sign                fill digest and sign the manifest
    verify              verify against a trusted publisher key

options:
  -h, --help            show this help message and exit
```

```console
root@kali:~# multimate-plugin keygen -h
usage: multimate-plugin keygen [-h] [--out OUT]

options:
  -h, --help  show this help message and exit
  --out OUT
```

```console
root@kali:~# multimate-plugin init -h
usage: multimate-plugin init [-h] [--dir DIR] plugin_id

positional arguments:
  plugin_id

options:
  -h, --help  show this help message and exit
  --dir DIR
```

```console
root@kali:~# multimate-plugin validate -h
usage: multimate-plugin validate [-h] dir

positional arguments:
  dir

options:
  -h, --help  show this help message and exit
```

```console
root@kali:~# multimate-plugin sign -h
usage: multimate-plugin sign [-h] --key KEY dir

positional arguments:
  dir

options:
  -h, --help  show this help message and exit
  --key KEY
```

```console
root@kali:~# multimate-plugin verify -h
usage: multimate-plugin verify [-h] --pub PUB dir

positional arguments:
  dir

options:
  -h, --help  show this help message and exit
  --pub PUB
```

#### multimate-plugin Usage Example

```console
private key: publisher.key (keep it secret)
public key:  publisher.pub -> +DgiD9UW+7a8Cu3k6rL9JGDt14LgctLvzBMqEZFE120=
created network.example.ping/manifest.json; edit it, build plugin.wasm, then `multimate-plugin sign network.example.ping`
signed network.example.ping 0.1.0 sha256=93a44bbb96c75121...
OK: network.example.ping 0.1.0 signed by trusted key
```

---

## Ecosystem

| | repository | role |
|---|---|---|
| 🟢 | [`multimate-contracts`](https://github.com/M-ultimate/multimate-contracts) | Single source of truth for every interface |
| 🟢 | [`multimate-core`](https://github.com/M-ultimate/multimate-core) | Control plane: PKI, mTLS, RBAC, hash-chained audit |
| 🟢 | [`multimate-agent`](https://github.com/M-ultimate/multimate-agent) | Zero-shell Linux agent over mutual TLS |
| 🟢 | [`multimate-collector`](https://github.com/M-ultimate/multimate-collector) | Agentless SNMPv3, Syslog and LLDP collection |
| 🟢 | [`multimate-console`](https://github.com/M-ultimate/multimate-console) | Web command center |
| 🟢 | [`multimate-cli`](https://github.com/M-ultimate/multimate-cli) | Command line for operators |
| ◀ | [`multimate-plugin-sdk`](https://github.com/M-ultimate/multimate-plugin-sdk) | Build, sign and verify plugins |
| 🟢 | [`multimate-plugins-community`](https://github.com/M-ultimate/multimate-plugins-community) | Community plugins and examples |
| 🟢 | [`multimate-docs`](https://github.com/M-ultimate/multimate-docs) | Specification, decisions, diagrams |
| 🟢 | [`multimate-deployment`](https://github.com/M-ultimate/multimate-deployment) | Install, lab and end-to-end test |

## Responsible use

> [!WARNING]
> M-Ultimate Eye of God is a **governance and administration platform for infrastructure you own or are explicitly authorised to manage**. Discovery only targets declared ranges; every action is authenticated, approved and recorded in a hash-chained audit log. Using it against systems without authorisation is illegal and outside the scope of this project.

## Contributing

```text
[1] read CONTRIBUTING.md        [2] make check must pass
[3] sign the CLA (bot asks)    [4] vulnerabilities → SECURITY.md, never public issues
```

<div align="center"><sub><code>M-ULTIMATE // EYE OF GOD</code> · Apache-2.0 · <a href="https://github.com/M-ultimate">github.com/M-ultimate</a></sub></div>
