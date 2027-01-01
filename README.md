# Parse1nt PS5 Payloads

Personal payload catalog for [PS5 Payload Manager](https://github.com/itsPLK/ps5-payload-manager).
It is updated automatically every 6 hours with GitHub Actions. No binaries are hosted here: each
download links to its author's release.

## Add to Payload Manager

In **Settings → Manage Sources → Add Source**, paste:

```text
https://parse1nt.github.io/ps5-payloads/payloads_v2.json
```

## Payloads

<!-- PAYLOADS_START -->
| Payload | Version | Description | Last updated | Links |
| --- | --- | --- | --- | --- |
| **ps5upload** | `v14.0.25` | Send games, apps and homebrew to a jailbroken PS5, and manage the console from your computer, phone or browser. | `2027-01-01` | [Repository](https://github.com/phantomptr/ps5upload) · [Download](https://github.com/phantomptr/ps5upload/releases/download/v14.0.25/ps5upload-14.0.25.elf) |
| **ElKerninoStuff** | `v0.2.0` | PS5 14.xx kstuff-ng | `2026-12-31` | [Repository](https://github.com/Fenix46/kstuff-ng-14.xx/) · [Download](https://github.com/Fenix46/kstuff-ng-14.xx/releases/download/v0.2.0/kstuff.elf) |
| **elnino-autoloader** | `elnino-v1.0.8` | Offline ElNino WebKit autoloader installer for PS5 14.00-14.42 | `2026-12-31` | [Repository](https://github.com/eymenhuda/elnino-autoloader) · [Download](https://github.com/eymenhuda/elnino-autoloader/releases/download/elnino-v1.0.8/eymenhuda-elninoautoloader.elf) |
| **ps5-fgng** | `v1.0.1` | FGNG (FrameGen NextGeneration): frame generation for PS5 and PS5 Pro. 30 → 60, 40 → 120 and 60 → 120, set from the game's own menu or your phone. | `2026-12-31` | [Repository](https://github.com/Swordpdf/ps5-fgng) · [Download](https://github.com/Swordpdf/ps5-fgng/releases/download/v1.0.1/ps5-fg-ng-1.0.1.elf) |
| **ps5-web-file-manager** | `v1.19` | A file manager for PS5 with a web UI. | `2026-12-30` | [Repository](https://github.com/owendswang/ps5-web-file-manager) · [Download](https://github.com/owendswang/ps5-web-file-manager/releases/download/v1.19/web-file-mgr-v1.19.elf) |
| **Kacpers-ViceTuner** | `v2.7.3` | Kacpers ViceTuner - PS5 14.23 (ElNino) port of ViceTuner with Adaptive FG Output FPS Cap | `2026-12-26` | [Repository](https://github.com/KacperFR/Kacpers-ViceTuner) · [Download](https://github.com/KacperFR/Kacpers-ViceTuner/releases/download/v2.7.3/KacpersViceTuner_v2.7.3.elf) |
| **kstuff-ng** | `v1.06` | kstuff-ng | `2026-12-26` | [Repository](https://github.com/EchoStretch/kstuff-ng) · [Download](https://github.com/EchoStretch/kstuff-ng/releases/download/v1.06/kstuff-14xx.elf) |
| **PrefBar** | `v0.4.2` | Standalone PS5 Performance Overlay | `2026-12-26` | [Repository](https://github.com/X1NONs/PrefBar) · [Download](https://github.com/X1NONs/PrefBar/releases/download/v0.4.2/Prefbar_V0.4.2.elf) |
| **ShadowMountPlus-14.23** | `1.7beta11-14.23.2` | Standalone private ShadowMountPlus 1.7beta11 with PS5 14.23 ShellCore offsets and pmap support | `2026-12-25` | [Repository](https://github.com/Fenix46/ShadowMountPlus-14.23/) · [Download](https://github.com/Fenix46/ShadowMountPlus-14.23/releases/download/1.7beta11-14.23.2/shadowmountplus.elf) |
| **nanoDNS** | `0.4a` | Playstation 5 DNS proxy server | `2026-12-24` | [Repository](https://github.com/drakmor/nanoDNS) · [Download](https://github.com/drakmor/nanoDNS/releases/download/0.4a/nanodns.elf) |
<!-- PAYLOADS_END -->

## Edit the catalog

- **Add, remove, or customize payloads:** [`sources/payloads.toml`](sources/payloads.toml).
- **Include lists from other repositories:** [`sources/lists.toml`](sources/lists.toml) (none enabled).

When changes are saved to `main`, the catalog is regenerated and published. Do not manually edit
`payloads.json`, `payloads_v2.json`, `icons.json`, or the table above.

Only `.elf` files are published. If a repository fails, its last known entry is retained
and a warning is shown in the Actions tab.

To run locally (Python 3.11 or later):

```bash
pip install pillow && python update_payloads.py
```

## Credits

Based on [ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror) by itsPLK, with ideas from
[ps5-payloads-atlas](https://github.com/lucaszhongsj/ps5-payloads-atlas) by lucaszhongsj.
Each payload belongs to its respective author.
