#pragma once

#include "settings/settings_type.h"

class PeerData;

namespace Window {
class SessionController;
} // namespace Window

namespace Ui {
class VerticalLayout;
} // namespace Ui

namespace Settings {

[[nodiscard]] Type ExteraId();
[[nodiscard]] Type ExteraGeneralId();
[[nodiscard]] Type ExteraAppearanceId();
[[nodiscard]] Type ExteraChatsId();
[[nodiscard]] Type ExteraPluginsId();
[[nodiscard]] Type ExteraOtherId();
[[nodiscard]] Type ExteraPluginsEngineId();
[[nodiscard]] Type ExteraNavigationId();
[[nodiscard]] Type ExteraAiChatId();
[[nodiscard]] Type ExteraPrivacyId();
[[nodiscard]] Type ExteraNetworkId();
[[nodiscard]] Type ExteraSupportId();
[[nodiscard]] Type ExteraOptimizationId();

void FillExteraPluginsEngine(
	not_null<Ui::VerticalLayout*> container,
	not_null<Window::SessionController*> controller);
} // namespace Settings
