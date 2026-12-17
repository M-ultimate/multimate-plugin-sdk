# multimate-sdk (Python)

Tools to build M-Ultimate plugins: validate a manifest against
`contracts/schemas/plugin-manifest.v1.json`, compute the entrypoint digest, and
sign or verify the manifest with Ed25519.

```bash
pip install -e ".[test]"
multimate-plugin keygen --out publisher        # publisher.key (0600) + publisher.pub
multimate-plugin init network.example.ping     # creates ./network.example.ping/manifest.json
multimate-plugin validate ./network.example.ping
multimate-plugin sign ./network.example.ping --key publisher.key
multimate-plugin verify ./network.example.ping --pub publisher.pub
```

The server verifies the same signature before installing a plugin.
