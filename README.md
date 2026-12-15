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
`~\scoop\apps\bsdtar\current\` (the `extract_dir` entry removes the version shell),
so the layout matches the manual install exactly — no `bsdtar-<version>-win64\`
subfolder:

```text
~\scoop\apps\bsdtar\current\        <- root (equivalent to C:\Tool\tar3\)
├── bsdtar.exe  (and bsdcat/bsdcpio/bsdunzip/iconv .exe)
├── *.dll (17 files)
├── README.md
└── licenses\                       <- 17 license texts, one level below
```

Scoop shims the five `.exe` files (`bin`) into `~\scoop\shims`, which is on PATH,
so no manual PATH edit is needed.

### Update

```powershell
scoop update bsdtar
```

### Manifest maintenance (automatic)

`.github/workflows/auto-update.yml` runs `scripts/update_manifest.py` every 6 hours
(and on demand from the **Actions** tab via **Run workflow**). It reads the latest
stable release of [kulkutie/bsdtar-win64-precompiled](https://github.com/kulkutie/bsdtar-win64-precompiled),
downloads `bsdtar-<tag>-win64.zip`, computes its SHA256, and commits only the
`version` and `architecture.64bit.hash` fields. `url` and `extract_dir` keep using
Scoop's `$version` template, so they need no edit.

Requirements for a new release to be picked up:

- published as a **stable** release (not a draft or pre-release);
- tag is the four-part version, e.g. `3.9.0.0`;
- asset basename is `bsdtar-<tag>-win64.zip` and the zip's internal top-level
  folder is `bsdtar-<tag>-win64`.

If the basename or top-level folder naming ever changes, update
`ASSET_TEMPLATE` in `scripts/update_manifest.py` together with the `url` /
`extract_dir` / `autoupdate` fields in `bucket/bsdtar.json`. The script refuses to
guess a missing asset and fails the run instead of writing a wrong manifest.

Manual fallback (Windows, in the bucket repo):

```powershell
.\bin\checkver.ps1 bsdtar -u
```

> Note: `3.8.11.0` was repackaged so the zip basename and its internal top-level
> folder are both `bsdtar-3.8.11.0-win64`. The earlier `bsdtar-tar_<version>_win64`
> naming was abandoned.
