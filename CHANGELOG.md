# Changelog

All notable changes to `simaptic-pack-bof-trustedsec-remote-ops` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.3]

### Fixed

- No longer ships an x86 build of `shspawnas`, which the module never declared or
  used. The registry refused 1.0.2 because of it.

## [1.0.2]

### Fixed

- Every module loads on Simaptic CE. In 1.0.0, 37 of its 40 modules were skipped at
  install, because they import the old `empire` package.

## [1.0.0]

### Added

- Initial release: 40 TrustedSec Remote Operations BOFs ported from
  [CS-Remote-OPs-BOF](https://github.com/trustedsec/CS-Remote-OPs-BOF)
  at commit `756cabbb`.
- Categories: management (25), persistence (2), credentials (9),
  privesc (3), lateral_movement (1).
- Depends on the `csharp-core` pack (`>=1.1.0`), which ships the RunCOFF
  loader the .NET agent runs BOF tasks through.
