# Jolt's Homebrew tap

[Jolt](https://github.com/jolteditor/jolt) for [Homebrew](https://brew.sh), on Macs with Apple silicon:

```sh
brew install --cask jolteditor/tap/jolt
```

| Cask | What it is |
|---|---|
| `jolt` | Latest stable release |
| `jolt-canary` | Built from the latest changes. Can be installed alongside `jolt` |

To install Canary, run `brew install --cask jolteditor/tap/jolt-canary`.

- **macOS blocks the app at first**, as it has no certificate from Apple. Open it once, then choose Open Anyway in System
  Settings, Privacy & Security.
- **It updates itself.** `brew upgrade` works too.
- **`brew uninstall --cask jolt`** keeps the settings. With `--zap` they go to the Trash.

## How it is kept up to date

A project starts the workflow `update.yml` when it has released a version. That runs `update.py`, which looks at the addresses in each cask and formula, finds the newest version in
those releases on GitHub, and commits the version and the hashes.
## Adding a cask or formula

Put it in `Casks` or `Formula`, with any version and hashes. It needs one `version`, and a `sha256` for each `url`. These have
to be files of a release in this organization, with `#{version}` in their names:

- `/releases/download/v#{version}/…` is for stable versions, from the release that GitHub marks as the latest.
- For the Canary cask, `update.py` reads `canary.json` from the project's `canary-feed` branch, checks the macOS archive
  against the release digest and updates the tag, version and hash together. For example, `0.2.0-canary.313` uses
  `/releases/download/canary-0.2.0-313/…`. The original `/download/canary/` URL stays valid through the migration.

Then run `./update.py`.

## License

Apache 2.0, see [LICENSE](LICENSE).
