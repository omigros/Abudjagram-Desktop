<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-en-dark.svg"><img src="docs/readme/hero-en-light.svg" width="100%" alt="Abudjagram Desktop — 0.1 Beta"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-en-l-dark.svg"><img src="docs/readme/bar-en-l-light.svg" width="16.192%" alt=""></picture><a href="https://github.com/omigros/Abudjagram-Desktop/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-en-1-dark.svg"><img src="docs/readme/bar-en-1-light.svg" width="17.434%" alt="Releases"></picture></a><a href="#build"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-en-2-dark.svg"><img src="docs/readme/bar-en-2-light.svg" width="15.738%" alt="Source"></picture></a><a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-en-3-dark.svg"><img src="docs/readme/bar-en-3-light.svg" width="16.958%" alt="GPL-3.0"></picture></a><a href="README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-en-4-dark.svg"><img src="docs/readme/bar-en-4-light.svg" width="16.786%" alt="Русский"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-en-r-dark.svg"><img src="docs/readme/bar-en-r-light.svg" width="16.192%" alt=""></picture>

[![Version](https://img.shields.io/badge/version-0.1%20Beta-8f4c36?style=for-the-badge)](https://github.com/omigros/Abudjagram-Desktop/releases) [![Stars](https://img.shields.io/github/stars/omigros/Abudjagram-Desktop?style=for-the-badge)](https://github.com/omigros/Abudjagram-Desktop/stargazers) [![GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-8f4c36?style=for-the-badge)](LICENSE)

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/about-en-dark.svg"><img src="docs/readme/about-en-light.svg" width="100%" alt="Highlights"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-1-en-dark.svg"><img src="docs/readme/feat-1-en-light.svg" width="49%" alt="Appearance"></picture>&nbsp;<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-2-en-dark.svg"><img src="docs/readme/feat-2-en-light.svg" width="49%" alt="Messages"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-3-en-dark.svg"><img src="docs/readme/feat-3-en-light.svg" width="49%" alt="Input and media"></picture>&nbsp;<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-4-en-dark.svg"><img src="docs/readme/feat-4-en-light.svg" width="49%" alt="Privacy"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-5-en-dark.svg"><img src="docs/readme/feat-5-en-light.svg" width="49%" alt="Notifications"></picture>&nbsp;<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-6-en-dark.svg"><img src="docs/readme/feat-6-en-light.svg" width="49%" alt="Open source"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/wave-dark.svg"><img src="docs/readme/wave-light.svg" width="100%" alt=""></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/install-en-dark.svg"><img src="docs/readme/install-en-light.svg" width="100%" alt="Installation"></picture>

<a href="https://github.com/omigros/Abudjagram-Desktop/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/btn-download-en-dark.svg"><img src="docs/readme/btn-download-en-light.svg" width="auto" alt="Windows releases"></picture></a>

</div>

**0.1 Beta** is available in the [Releases](https://github.com/omigros/Abudjagram-Desktop/releases/tag/v0.1-beta) section. This preliminary build is intended for offline testing.

Download the portable Windows x64 EXE. On first opening it extracts the client and required DLLs into a separate folder alongside itself. A ZIP is also available for manual extraction.

<a id="build"></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hdr-build-en-dark.svg"><img src="docs/readme/hdr-build-en-light.svg" width="100%" alt="Build from source"></picture>

Building requires MSVC x64, the Windows SDK, CMake, Qt 6 and the project dependencies.

See the [Windows build prerequisites](abudjagram/README.md). Configure your own Telegram API parameters locally.

    cmake --build out --config Release --target Telegram

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hdr-faq-en-dark.svg"><img src="docs/readme/hdr-faq-en-light.svg" width="100%" alt="FAQ"></picture>

<details><summary>Which Windows versions are supported?</summary>

Windows 10 and 11 x64 are the project targets. Testing on both systems is ongoing.
</details>

<details><summary>Where are settings stored?</summary>

The client uses its own AbudjagramDesktop profile.
</details>

<details><summary>How do I update the client?</summary>

Download new versions manually from Releases.
</details>

## License and credits

Project maintainer — **omigros**. An unofficial Telegram client. See [LICENSE](LICENSE), [LEGAL](LEGAL) and the [source and asset provenance documentation](abudjagram/README.md) for copyright and distribution terms.
