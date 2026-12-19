#include "extera/exd_settings_sync.h"

#include "apiwrap.h"
#include "base/timer.h"
#include "base/unixtime.h"
#include "data/data_peer.h"
#include "data/data_session.h"
#include "data/data_user.h"
#include "extera/extera_config.h"
#include "main/main_session.h"
#include "settings.h"

#include <QtCore/QDir>
#include <QtCore/QFile>
#include <QtCore/QJsonArray>
#include <QtCore/QJsonDocument>
#include <QtCore/QJsonObject>
#include <QtCore/QSaveFile>

namespace Exd::SettingsSync {
namespace {

[[nodiscard]] bool IsLocalKey(const QString &key) {
	return (key == u"abudjagram_setup_done"_q)
		|| key.startsWith(u"exd_sync_"_q)
		|| (key == u"install_conf"_q)
		|| (key == u"md3_intro_shown"_q)
		|| key.startsWith(u"migrated_"_q);
}

[[nodiscard]] bool IsSecretKey(const QString &key) {
	const auto lower = key.toLower();
	for (const auto &part : {
			u"token"_q,
			u"secret"_q,
			u"password"_q,
			u"api_key"_q,
			u"apikey"_q,
			u"_key"_q }) {
		if (lower.contains(part)) {
			return true;
		}
	}
	return false;
}

[[nodiscard]] QString PresetsPath() {
	return cWorkingDir() + u"tdata/exd_presets.json"_q;
}

[[nodiscard]] QJsonObject ReadPresets() {
	auto file = QFile(PresetsPath());
	if (!file.open(QIODevice::ReadOnly)) {
		return QJsonObject();
	}
	return QJsonDocument::fromJson(file.readAll()).object();
}

void WritePresets(const QJsonObject &presets) {
	QDir().mkpath(QFileInfo(PresetsPath()).absolutePath());
	auto file = QSaveFile(PresetsPath());
	if (file.open(QIODevice::WriteOnly | QIODevice::Truncate)) {
		const auto bytes = QJsonDocument(presets).toJson(QJsonDocument::Compact);
		if (file.write(bytes) == bytes.size()) {
			file.commit();
		} else {
			file.cancelWriting();
		}
	}
}

[[nodiscard]] QJsonObject CurrentSettings(bool includeSecrets) {
	auto result = QJsonDocument::fromJson(
		Extera::Config::Instance().exportJson()).object();
	for (const auto &key : result.keys()) {
		if (IsLocalKey(key) || (!includeSecrets && IsSecretKey(key))) {
			result.remove(key);
		}
	}
	return result;
}

void ApplySettings(const QJsonObject &settings) {
	auto filtered = QJsonObject();
	for (auto i = settings.begin(); i != settings.end(); ++i) {
		if (!IsLocalKey(i.key())) {
			filtered.insert(i.key(), i.value());
		}
	}
	Extera::Config::Instance().importJson(
		QJsonDocument(filtered).toJson(QJsonDocument::Compact));
}

} // namespace

QStringList Presets() {
	auto result = ReadPresets().keys();
	result.sort(Qt::CaseInsensitive);
	return result;
}

void SavePreset(const QString &name) {
	auto presets = ReadPresets();
	presets.insert(name, CurrentSettings(false));
	WritePresets(presets);
	Extera::Config::Instance().setInt(
		u"exd_presets_changed"_q,
		int(base::unixtime::now()));
}

bool ApplyPreset(const QString &name) {
	const auto presets = ReadPresets();
	if (!presets.contains(name)) {
		return false;
	}
	ApplySettings(presets.value(name).toObject());
	return true;
}

void DeletePreset(const QString &name) {
	auto presets = ReadPresets();
	presets.remove(name);
	WritePresets(presets);
	Extera::Config::Instance().setInt(
		u"exd_presets_changed"_q,
		int(base::unixtime::now()));
}

} // namespace Exd::SettingsSync
