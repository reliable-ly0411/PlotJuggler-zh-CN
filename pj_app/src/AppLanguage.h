// SPDX-License-Identifier: MPL-2.0
#pragma once

#include <QByteArray>
#include <QList>
#include <QString>
#include <QStringList>
#include <QTranslator>

class QCoreApplication;
class QSettings;

namespace PJ {

// Owns the startup translator for the entire UI lifetime. Construct after the
// settings backend is ready and before any window; destroy before the app.
// Changing the saved preference never retranslates an existing widget tree.
class AppLanguage final {
 public:
  static inline const QString kPreferenceKey = QStringLiteral("Preferences::language");

  // Canonical persisted code plus an endonym recognizable in every UI locale.
  struct Choice {
    QString code;
    QString native_name;
  };

  [[nodiscard]] static QList<Choice> supportedLanguages();

  struct CliLanguageSelection {
    QString language;
    QString unsupported_value;
  };

  // True for zh_CN/zh-CN, zh_TW/zh-TW, and en_US/en-US.
  [[nodiscard]] static bool isSupportedLanguage(const QString& language);

  // Accepts the exact supported locale codes, also with BCP-47 hyphens.
  // Other regions/scripts are not guessed; unsupported values use English.
  [[nodiscard]] static QString normalizedLanguage(const QString& language);

  // A fresh profile starts in Simplified Chinese, independent of the OS locale.
  [[nodiscard]] static QString preferredLanguage(const QSettings& settings);

  // Resolves the session language from --language in `arguments` (or `settings` when absent) before
  // QCommandLineParser runs, so --help translates too. Leaves `unsupported_value` empty when valid or absent.
  [[nodiscard]] static CliLanguageSelection resolveCliLanguage(const QStringList& arguments, const QSettings& settings);

  explicit AppLanguage(QCoreApplication& app, const QString& language);
  ~AppLanguage();

  AppLanguage(const AppLanguage&) = delete;
  AppLanguage& operator=(const AppLanguage&) = delete;

  [[nodiscard]] const QString& language() const {
    return language_;
  }
  [[nodiscard]] bool catalogLoaded() const {
    return catalog_loaded_;
  }

 private:
  QCoreApplication& app_;
  QString language_;
  QTranslator translator_;
  bool catalog_loaded_ = false;
  QByteArray previous_plugin_language_;
  bool previous_plugin_language_set_ = false;
};

}  // namespace PJ
