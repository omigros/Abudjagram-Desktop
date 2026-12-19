#include "extera/extera_supporter_gifts.h"

namespace Extera::SupporterGifts {

// The shared gifts panel also serves standard Telegram gifts.
Gift ForUser(uint64) {
	return {};
}

rpl::producer<> Changes() {
	return rpl::never<>();
}

bool CanIssue(uint64) {
	return false;
}

void Refresh(uint64, bool) {
}

void EnsureArtwork(const QString &) {
}

QImage Artwork(const QString &) {
	return {};
}

void SetBanned(uint64, uint64, bool, const QString &,
		std::function<void(bool, const QString &)> done) {
	done(false, u"Unavailable"_q);
}

void Issue(uint64, uint64, const QString &, const QString &,
		std::function<void(bool, const QString &)> done) {
	done(false, u"Unavailable"_q);
}

} // namespace Extera::SupporterGifts
