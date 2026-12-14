# kulkutie Scoop bucket

Scoop bucket for the Windows x64 precompiled `bsdtar` / `libarchive` builds from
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

1. `version` — the release tag (e.g. `3.8.12.0`).
2. `architecture.64bit.url` — the matching `bsdtar-<core>-win64.zip` asset URL.
3. `architecture.64bit.hash` — the zip SHA256 from that release's `SHA256SUMS.txt`.
4. `architecture.64bit.extract_dir` — the zip's top-level folder name.
