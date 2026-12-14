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
2. `architecture.64bit.url` — the matching asset URL. From the next release on, the
   Windows zip basename is `bsdtar-tar_<version>_win64.zip` (underscores, four-part
   version), e.g. `bsdtar-tar_3.9.0.0_win64.zip`.
3. `architecture.64bit.hash` — the zip SHA256 from that release's `SHA256SUMS.txt`.
4. `architecture.64bit.extract_dir` — the zip's actual top-level folder name.

> Note: the `3.8.11.0` zip was republished under the new basename
> `bsdtar-tar_3.8.11.0_win64.zip`; its internal top-level folder is still
> `bsdtar-3.8.11-win64/`, so `extract_dir` keeps that value. From `3.9.0.0` onward
> the internal folder follows the same `bsdtar-tar_<version>_win64` basename.
