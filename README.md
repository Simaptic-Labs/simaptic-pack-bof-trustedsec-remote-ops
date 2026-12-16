# simaptic-pack-bof-trustedsec-remote-ops

TrustedSec Remote Operations BOFs

This Empire module pack is maintained by hand: its modules were never part of
Empire core. See [CONTRIBUTING.md](CONTRIBUTING.md).

- The module list is in [`pack/README.md`](pack/README.md).
- The pack is installed through Empire's module marketplace and the plugin
  registry, not by cloning this repository. See [docs/INSTALLING.md](docs/INSTALLING.md).
- The modules are for authorized security testing, red-team engagements and
  research only. See [docs/SECURITY.md](docs/SECURITY.md).

Documentation: [docs/INSTALLING.md](docs/INSTALLING.md),
[docs/SECURITY.md](docs/SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md).

## Sources and licenses

Every vendored source under `src/<tool>/` is pinned to an upstream commit in
[`UPSTREAM.yaml`](UPSTREAM.yaml). CI rebuilds each module from that pinned source.

<!-- sources:start -->
| Source | Upstream | Commit | License |
|---|---|---|---|
| `src/Remote` | [trustedsec/CS-Remote-OPs-BOF](https://github.com/trustedsec/CS-Remote-OPs-BOF) | [`756cabb`](https://github.com/trustedsec/CS-Remote-OPs-BOF/tree/756cabbb4f2ac64e1b9799e09b4fc12f305db915) | GPL-2.0 |
| `src/common` | [trustedsec/CS-Remote-OPs-BOF](https://github.com/trustedsec/CS-Remote-OPs-BOF) | [`756cabb`](https://github.com/trustedsec/CS-Remote-OPs-BOF/tree/756cabbb4f2ac64e1b9799e09b4fc12f305db915) | GPL-2.0 |
<!-- sources:end -->
