#include "extera/extera_app_icon.h"

namespace Extera::AppIcon {

QImage Current(int size) {
	static const auto image = QImage(u":/gui/art/abudjagram.png"_q)
		.convertToFormat(QImage::Format_ARGB32_Premultiplied);
	return image.scaledToWidth(size, Qt::SmoothTransformation);
}

} // namespace Extera::AppIcon
