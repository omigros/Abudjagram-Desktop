#pragma once

class PeerData;

namespace Ui::Text {
class CustomEmoji;
struct CustomEmojiPaintContext;
} // namespace Ui::Text

namespace Extera {

struct TrustedSource {
	uint64 id = 0;
	QString username;
};

[[nodiscard]] rpl::producer<> BadgesChanges();
void PaintBadgeEmoji(
	QPainter &p,
	not_null<Ui::Text::CustomEmoji*> emoji,
	const Ui::Text::CustomEmojiPaintContext &context);

[[nodiscard]] DocumentId BadgeEmoji(not_null<PeerData*> peer);
[[nodiscard]] DocumentId BadgeSecondEmoji(not_null<PeerData*> peer);
[[nodiscard]] DocumentId BadgeTypeEmoji(const QString &type);
[[nodiscard]] bool IsBadgeEmoji(DocumentId id);
[[nodiscard]] std::optional<std::vector<TrustedSource>> TrustedSources();
[[nodiscard]] bool IsTrustedHash(const QString &sha256);

} // namespace Extera
