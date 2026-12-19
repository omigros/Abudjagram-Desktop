#include "extera/extera_welcome.h"

#include "base/call_delayed.h"
#include "core/application.h"
#include "extera/extera_config.h"
#include "extera/maw_onboarding.h"
#include "main/main_domain.h"
#include "main/main_session.h"
#include "window/window_controller.h"
#include "window/window_session_controller.h"

namespace Extera {
namespace {

void ShowWhenReady(Main::Session *session, int attempts) {
	if (!Core::IsAppLaunched() || Core::App().passcodeLocked()
			|| Bool(u"abudjagram_setup_done"_q)) {
		return;
	}
	const auto window = Core::App().activePrimaryWindow();
	const auto controller = window ? window->sessionController() : nullptr;
	if (controller && &controller->session() == session) {
		ShowWelcomeBox(controller);
	} else if (attempts > 0) {
		base::call_delayed(500, session, [=] { ShowWhenReady(session, attempts - 1); });
	}
}

} // namespace

void ShowWelcomeBox(not_null<Window::SessionController*> controller) {
	Maw::Onboarding::Show(controller);
}

void StartWelcome() {
	static auto lifetime = rpl::lifetime();
	rpl::combine(
		Core::App().domain().activeSessionValue(),
		Core::App().passcodeLockValue()
	) | rpl::on_next([](Main::Session *session, bool locked) {
		if (session && !locked && !Bool(u"abudjagram_setup_done"_q)) {
			base::call_delayed(900, session, [=] { ShowWhenReady(session, 20); });
		}
	}, lifetime);
}

} // namespace Extera
