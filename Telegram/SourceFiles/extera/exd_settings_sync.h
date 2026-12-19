#pragma once

namespace Exd::SettingsSync {

QStringList Presets();
void SavePreset(const QString &name);
bool ApplyPreset(const QString &name);
void DeletePreset(const QString &name);

} // namespace Exd::SettingsSync
