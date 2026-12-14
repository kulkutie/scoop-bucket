# kulkutie Scoop bucket

Scoop bucket for the Windows x64 precompiled `bsdtar` (tar CLI archiver) builds from
[kulkutie/bsdtar-win64-precompiled](https://github.com/kulkutie/bsdtar-win64-precompiled).

## Install

```powershell
scoop bucket add kulkutie https://github.com/kulkutie/scoop-bucket
scoop install bsdtar
```

After install, open a new terminal and run `bsdtar --version`.

## Update

```powershell
scoop update bsdtar
```

## Manifest maintenance

Each manifest in `bucket/` pins one release tag and the SHA256 of its Windows zip.
When a new release is published, update `bucket/bsdtar.json`:

1. `version` — the release tag (four-part `x.x.x.x`, e.g. `3.9.0.0`).
2. `architecture.64bit.url` — the matching asset URL. The Windows zip basename is
   `bsdtar-<version>-win64.zip` (hyphens, four-part version), e.g.
   `bsdtar-3.9.0.0-win64.zip`.
3. `architecture.64bit.hash` — the zip SHA256 from that release's `SHA256SUMS.txt`.
4. `architecture.64bit.extract_dir` — the zip's top-level folder name, which matches
   the zip basename stem, e.g. `bsdtar-3.9.0.0-win64`.

> Note: `3.8.11.0` was repackaged so the zip basename and its internal top-level
> folder are both `bsdtar-3.8.11.0-win64`. The earlier `bsdtar-tar_<version>_win64`
> naming was abandoned.
