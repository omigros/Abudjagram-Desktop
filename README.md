<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hero-ru-dark.svg"><img src="docs/readme/hero-ru-light.svg" width="100%" alt="Abudjagram Desktop — 0.1 Beta"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-ru-l-dark.svg"><img src="docs/readme/bar-ru-l-light.svg" width="15.868%" alt=""></picture><a href="https://github.com/omigros/Abudjagram-Desktop/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-ru-1-dark.svg"><img src="docs/readme/bar-ru-1-light.svg" width="15.738%" alt="Релизы"></picture></a><a href="#build"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-ru-2-dark.svg"><img src="docs/readme/bar-ru-2-light.svg" width="18.882%" alt="Исходники"></picture></a><a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-ru-3-dark.svg"><img src="docs/readme/bar-ru-3-light.svg" width="16.958%" alt="GPL-3.0"></picture></a><a href="README.en.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-ru-4-dark.svg"><img src="docs/readme/bar-ru-4-light.svg" width="15.986%" alt="English"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/bar-ru-r-dark.svg"><img src="docs/readme/bar-ru-r-light.svg" width="15.868%" alt=""></picture>

[![Version](https://img.shields.io/badge/version-0.1%20Beta-8f4c36?style=for-the-badge)](https://github.com/omigros/Abudjagram-Desktop/releases) [![Stars](https://img.shields.io/github/stars/omigros/Abudjagram-Desktop?style=for-the-badge)](https://github.com/omigros/Abudjagram-Desktop/stargazers) [![GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-8f4c36?style=for-the-badge)](LICENSE)

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/about-ru-dark.svg"><img src="docs/readme/about-ru-light.svg" width="100%" alt="Главное в Abudjagram"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-1-ru-dark.svg"><img src="docs/readme/feat-1-ru-light.svg" width="49%" alt="Оформление"></picture>&nbsp;<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-2-ru-dark.svg"><img src="docs/readme/feat-2-ru-light.svg" width="49%" alt="Сообщения"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-3-ru-dark.svg"><img src="docs/readme/feat-3-ru-light.svg" width="49%" alt="Ввод и медиа"></picture>&nbsp;<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-4-ru-dark.svg"><img src="docs/readme/feat-4-ru-light.svg" width="49%" alt="Приватность"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-5-ru-dark.svg"><img src="docs/readme/feat-5-ru-light.svg" width="49%" alt="Уведомления"></picture>&nbsp;<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/feat-6-ru-dark.svg"><img src="docs/readme/feat-6-ru-light.svg" width="49%" alt="Открытый код"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/wave-dark.svg"><img src="docs/readme/wave-light.svg" width="100%" alt=""></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/install-ru-dark.svg"><img src="docs/readme/install-ru-light.svg" width="100%" alt="Установка"></picture>

<a href="https://github.com/omigros/Abudjagram-Desktop/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/btn-download-ru-dark.svg"><img src="docs/readme/btn-download-ru-light.svg" width="auto" alt="Релизы Windows"></picture></a>

</div>

**0.1 Beta** доступна в разделе [Releases](https://github.com/omigros/Abudjagram-Desktop/releases/tag/v0.1-beta). Это предварительная сборка для офлайн-тестирования.

Скачайте портативный EXE для Windows x64. При первом открытии он распакует клиент и необходимые DLL в отдельную папку рядом с собой. Также доступен ZIP для ручной распаковки.

<a id="build"></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hdr-build-ru-dark.svg"><img src="docs/readme/hdr-build-ru-light.svg" width="100%" alt="Сборка из исходников"></picture>

Для сборки требуются MSVC x64, Windows SDK, CMake, Qt 6 и зависимости проекта.

См. [инструкцию подготовки Windows](abudjagram/README.md). Используйте собственные значения Telegram API в локальной конфигурации.

    cmake --build out --config Release --target Telegram

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/hdr-faq-ru-dark.svg"><img src="docs/readme/hdr-faq-ru-light.svg" width="100%" alt="Частые вопросы"></picture>

<details><summary>Какие версии Windows поддерживаются?</summary>

Цель проекта — Windows 10 и 11 x64. Проверка обеих систем продолжается.
</details>

<details><summary>Где хранятся настройки?</summary>

Для клиента выделен собственный профиль AbudjagramDesktop.
</details>

<details><summary>Как обновлять клиент?</summary>

Новые версии скачиваются вручную из раздела Releases.
</details>

## Лицензия и авторство

Сопровождающий проекта — **omigros**. Неофициальный клиент Telegram. Условия распространения и сведения об авторах находятся в [LICENSE](LICENSE), [LEGAL](LEGAL) и [документации о происхождении исходников и ресурсов](abudjagram/README.md).
