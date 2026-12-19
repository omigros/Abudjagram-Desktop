#include "extera/extera_badges.h"
#include "ui/text/text_custom_emoji.h"

namespace Extera {

// Shared message and profile renderers still query the optional badge provider.
rpl::producer<> BadgesChanges() {
	return rpl::never<>();
}

DocumentId BadgeEmoji(not_null<PeerData*>) {
	return {};
}

DocumentId BadgeSecondEmoji(not_null<PeerData*>) {
	return {};
}

DocumentId BadgeTypeEmoji(const QString &) {
	return {};
}

bool IsBadgeEmoji(DocumentId) {
	return false;
}

void PaintBadgeEmoji(
		QPainter &p,
		not_null<Ui::Text::CustomEmoji*> emoji,
		const Ui::Text::CustomEmojiPaintContext &context) {
	emoji->paint(p, context);
}

std::optional<std::vector<TrustedSource>> TrustedSources() {
	return std::nullopt;
}

bool IsTrustedHash(const QString &) {
	return false;
}

} // namespace Extera
