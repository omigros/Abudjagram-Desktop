#include "extera/extera_update.h"
#include "core/version.h"

namespace Extera::Update {

QString VersionText() {
	return QString::fromLatin1(AppVersionStr);
}

} // namespace Extera::Update
