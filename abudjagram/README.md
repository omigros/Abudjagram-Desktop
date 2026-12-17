# Abudjagram Desktop: bootstrap for Windows

Abudjagram is a planned native, unofficial Telegram client based on MawGram / exDesktop / Telegram Desktop. The old web-based Abudjagram is not the base and is not a remote for this checkout.

- Source baseline: MawGram `main`, commit `6b35ae49cb82a1cd262f36e30f69ddcdca98e1f3`. This is a fixed starting point, not a claim of a stable Windows release.
- Target: Windows 10 x64 (19044 LTSC as a verification target) and Windows 11 x64. Support is not verified until the Release portable package is launched on both. The current upstream only declares Linux workflows in this tree.
- The bootstrap imports the separately tracked assets below, and provides a read-only build preflight. It does not build, install or run the upstream app, use an existing Telegram account, create a remote or publish anything.

## Assets only from the old project

Source tree: https://github.com/omigros/abudjagram/tree/948713b00e7012f957c113130bdaaa97ac987bec

| Local asset | Original file | Verified Git blob |
|---|---|---|
| `branding/app-girl-a.ico` | `electron/app-icons/girl-A.ico` | `67166b4554e7a69cb1b3e8ceb200611c8cb236f2` |
| `branding/app-girl-a.png` | `electron/app-icons/girl-A.png` | `85fdfeaf4a8b7eefd5b8fb2db7d69d776068dc8f` |
| `branding/tray-girl-a.png` | `electron/tray-icons/girl-A.png` | `fbf80a989c0c2912f7354f66de99ed7e8ad31acd` |
| `branding/launcher-original.png` | `electron/icon.png` | `49e9c4fec4de349c97e5125b59d084e781ac4559` |

The previous app's default app/tray selection was `girl-A`. Its repository provides GPLv3 at the root; downstream packaging should additionally confirm the illustration provenance and whether an editable art source must accompany the icons. Keep upstream attribution. The images are staged separately, not yet wired into native resources. No browser application code is imported.

## Build gates

1. Run `./abudjagram/Test-WindowsBuildPrerequisites.ps1` from PowerShell after opening an x64 Visual Studio developer environment. This only inspects the checkout and available tools; it doesn't download or change anything.
2. Use the x64 MSVC toolset and Windows SDK supported by the pinned checkout, CMake and real Python. Review `Telegram/build/prepare/prepare.py` before using its Windows dependency recipe. Follow the [MawGram build instructions](https://github.com/mawwki/MawGram#readme) and compare the [upstream Windows guide](https://github.com/telegramdesktop/tdesktop/blob/dev/docs/building-win.md) against the fixed revision. The pinned project resolves its Libraries and ThirdParty directories alongside the repository; choose a fresh build workspace and don't overwrite existing dependency layouts. `Telegram/CMakeLists.txt` prefers embedded Python 3.11 for plugin dependencies, has a fallback to Python development files, and separately checks for a Python 3.12 helper for the optional WebSocket proxy distribution.
3. Build the unchanged reference from commit `6b35ae4` in a separate location. From its `Telegram` directory, configuration entry point is `python configure.py x64`; maintainers pass their own API ID/hash using the supported `TDESKTOP_API_ID` and `TDESKTOP_API_HASH` properties. Never put real values in Git, diagnostics, or a ZIP. From the repository root, build with `cmake --build out --config Release --target Telegram`. A developer should not launch this reference against personal profiles.
4. Only after the baseline works, wire the ICO and the native image resources; replace Windows product metadata, use a unique NS/IPC/AppUserModel identity, disable inherited auto-update with the verified `DESKTOP_APP_DISABLE_AUTOUPDATE` build path, and audit all remaining update triggers. The old web version uses `%APPDATA%\Abudjagram`. Use a separate native profile identity, e.g. `%LOCALAPPDATA%\AbudjagramDesktop`, and a separate explicit portable folder, without migrating any `tdata`. Display name remains Abudjagram.
5. Check native startup, profile/instance isolation, tray, no inherited background updating, and app resources on Windows 10 and Windows 11 independently. Do not claim release support from compilation alone. Test normal Telegram features only with a separate authorized account and audit inherited features against the [Telegram API terms](https://core.telegram.org/api/terms).
