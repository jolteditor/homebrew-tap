# Jolt's Homebrew tap

[Jolt](https://github.com/jolteditor/jolt) for [Homebrew](https://brew.sh), on Macs with Apple silicon:

```sh
brew install --cask jolteditor/tap/jolt-canary
```

| Cask | What it is |
|---|---|
| `jolt-canary` | The newest builds. It installs beside `jolt`, with settings of its own |
| `jolt` | Jolt. It comes with the first stable version |

- **macOS blocks the app at first**, as it has no certificate from Apple. Open it once, then choose Open Anyway in System
  Settings, Privacy & Security.
- **It updates itself.** `brew upgrade` works too.
- **`brew uninstall --cask jolt-canary`** keeps the settings. With `--zap` they go to the Trash.

## How it is kept up to date

A project starts the workflow `update.yml` when it has released a version. That runs `update.py`, which looks at the addresses in each cask and formula, finds the newest version in
those releases on GitHub, and commits the version and the hashes.
## Adding a cask or formula

Put it in `Casks` or `Formula`, with any version and hashes. It needs one `version`, and a `sha256` for each `url`. These have
to be files of a release in this organization, with `#{version}` in their names:

- `/releases/download/v#{version}/…` is for stable versions, from the release that GitHub marks as the latest.
- `/releases/download/canary/…` is for versions such as `0.2.0-canary.142`, which are all in the release `canary`.

Then run `./update.py`.

## License

Apache 2.0, see [LICENSE](LICENSE).
