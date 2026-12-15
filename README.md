### kulkutie Scoop bucket

Scoop bucket for the Windows x64 precompiled `bsdtar` (tar CLI archiver) builds from
[kulkutie/bsdtar-win64-precompiled](https://github.com/kulkutie/bsdtar-win64-precompiled).

### Install

```powershell
scoop bucket add kulkutie https://github.com/kulkutie/scoop-bucket
scoop install bsdtar
```

After install, open a new terminal and run `bsdtar --version`.

### Installed layout

Scoop unpacks the zip and promotes its top-level folder's contents into
`~/scoop/apps/bsdtar/current/` (the `extract_dir` entry removes the version shell),
so the layout matches the manual install exactly — no `bsdtar-<version>-win64\`
subfolder:

```text
~/scoop/apps/bsdtar/current/        <- root (equivalent to C:\Tool\tar3\)
├── bsdtar.exe  (and bsdcat/bsdcpio/bsdunzip/iconv .exe)
├── *.dll (17 files)
├── README.md
└── licenses\                       <- 17 license texts, one level below
```

Scoop shims the five `.exe` files (`bin`) into `~/scoop/shims`, which is on PATH,
so no manual PATH edit is needed.

### Update

```powershell
scoop update bsdtar
```

### Manifest maintenance

Each manifest in `bucket/` pins one release tag and the SHA256 of its Windows zip.
The `url` and `extract_dir` fields use Scoop's `$version` variable, so when a new
release is published under the same naming convention (`bsdtar-<x.x.x.x>-win64.zip`
with a matching internal top-level folder), only two fields change:

1. `version` — the release tag (four-part `x.x.x.x`, e.g. `3.9.0.0`).
2. `architecture.64bit.hash` — the zip SHA256 from that release's `SHA256SUMS.txt`.

`url` (`.../download/$version/bsdtar-$version-win64.zip`) and `extract_dir`
(`bsdtar-$version-win64`) follow automatically. If the basename or internal
top-level folder naming ever changes, update those two fields as well.

> Note: `3.8.11.0` was repackaged so the zip basename and its internal top-level
> folder are both `bsdtar-3.8.11.0-win64`. The earlier `bsdtar-tar_<version>_win64`
> naming was abandoned.
