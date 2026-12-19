#include "extera/maw_onboarding.h"

#include "extera/extera_config.h"
#include "lang/lang_keys.h"
#include "styles/style_boxes.h"
#include "styles/style_layers.h"
#include "ui/layers/generic_box.h"
#include "ui/widgets/checkbox.h"
#include "ui/widgets/labels.h"
#include "window/window_session_controller.h"

namespace Maw::Onboarding {

void Show(not_null<Window::SessionController*> controller) {
	static QPointer<Ui::GenericBox> open;
	if (open) {
		return;
	}
	controller->show(Box([](not_null<Ui::GenericBox*> box) {
		open = box.get();
		box->setTitle(tr::lng_exd_wizard_welcome());
		box->setWidth(st::boxWideWidth);
		const auto option = [=](const QString &key, const QString &label) {
			return box->addRow(object_ptr<Ui::Checkbox>(
				box, label, Extera::Bool(key), st::defaultBoxCheckbox),
				st::boxRowPadding);
		};
		const auto animations = option(
			u"maw_anim_enabled"_q, tr::lng_exd_anim_enable(tr::now));
		const auto splash = option(
			u"maw_anim_splash"_q, tr::lng_exd_anim_splash(tr::now));
		const auto seconds = option(
			u"time_with_seconds"_q, tr::lng_extera_time_seconds(tr::now));
		const auto stories = option(
			u"hide_stories"_q, tr::lng_extera_hide_stories(tr::now));
		const auto finish = [=] {
			auto &config = Extera::Config::Instance();
			config.setBool(u"abudjagram_setup_done"_q, true);
			config.saveNow();
			box->closeBox();
		};
		box->addButton(tr::lng_settings_save(), [=] {
			auto &config = Extera::Config::Instance();
			config.setBool(u"maw_anim_enabled"_q, animations->checked());
			config.setBool(u"maw_anim_splash"_q, splash->checked());
			config.setBool(u"time_with_seconds"_q, seconds->checked());
			config.setBool(u"hide_stories"_q, stories->checked());
			finish();
		});
		box->addButton(tr::lng_cancel(), finish);
	}));
}

} // namespace Maw::Onboarding
