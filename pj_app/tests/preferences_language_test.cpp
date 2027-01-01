// SPDX-License-Identifier: MPL-2.0
#include <gtest/gtest.h>

#include <QApplication>
#include <QDir>
#include <QFontInfo>
#include <QFontMetrics>
#include <QImage>
#include <QLabel>
#include <QMenu>
#include <QPixmap>
#include <QPushButton>
#include <QScrollArea>
#include <QSettings>
#include <QStackedWidget>
#include <QTemporaryDir>
#include <QTest>
#include <iomanip>

#include "AppLanguage.h"
#include "MainWindow.h"
#include "PreferencesDialog.h"
#include "Theme.h"
#include "TitleBar.h"
#include "pj_widgets/Colormap.h"
#include "pj_widgets/ComboBox.h"
#include "pj_widgets/ToggleSwitch.h"
#include "support/gui_test_env.h"
#include "support/isolated_main_window.h"
#include "ui/LeftPanel.h"

using namespace Qt::StringLiterals;

namespace {

// Optional CI artifacts contain only this process's synthetic data and private
// profile. The pixel grab is exercised locally too, without writing screenshots.
void captureAcceptance(QWidget& widget, const QString& name) {
  widget.show();
  QTest::qWait(100);
  ASSERT_TRUE(widget.isVisible());
  const QImage image = widget.grab().toImage();
  ASSERT_FALSE(image.isNull());
  const QString directory = qEnvironmentVariable("PJ_GUI_ACCEPTANCE_DIR");
  if (!directory.isEmpty()) {
    ASSERT_TRUE(QDir().mkpath(directory));
    EXPECT_TRUE(image.save(QDir(directory).filePath(name + u".png"_s), "PNG"));
  }
  // A nonempty screenshot and correct translated strings can still contain
  // only missing-glyph boxes when a headless platform has no font database.
  const QFontMetrics metrics(widget.font());
  for (const auto codepoint : u"PlotJuggler中文文件语言首选项繁體檔案儲存語言偏好設定台灣"_s.toUcs4()) {
    EXPECT_TRUE(metrics.inFontUcs4(codepoint)) << "Missing UI glyph U+" << std::hex << codepoint;
  }
}

// Use the actual shell and its menu widget, not translation lookups alone. Each
// discovered test owns a fresh process, as required by MainWindow teardown.
void renderMainWindow(const QString& language) {
  const PJ::AppLanguage running(*qApp, language);
  EXPECT_EQ(running.catalogLoaded(), language != u"en_US"_s);
  const QTemporaryDir extensions;
  ASSERT_TRUE(extensions.isValid());
  pj_app_test::IsolatedMainWindow window(extensions.path());
  ASSERT_TRUE(window.populateTestData());
  window.resize(1280, 800);
  const QString file_title = window.titleBar()->fileMenu()->title();
  if (language != u"en_US"_s) {
    EXPECT_NE(file_title, u"&File"_s);
    EXPECT_EQ(file_title, QCoreApplication::translate("PJ::TitleBar", "&File"));
  } else {
    EXPECT_EQ(file_title, u"&File"_s);
  }
  captureAcceptance(window, u"main-window-"_s + language);
}

void renderPreferences(const QString& language) {
  const PJ::AppLanguage running(*qApp, language);
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  dialog.showPage(PJ::PreferencesDialog::kAppearancePage);
  const auto* label = dialog.findChild<QLabel*>(u"labelLanguage"_s);
  ASSERT_NE(label, nullptr);
  if (language != u"en_US"_s) {
    EXPECT_NE(label->text(), u"Language:"_s);
    EXPECT_EQ(label->text(), QCoreApplication::translate("PreferencesContent", "Language:"));
  } else {
    EXPECT_EQ(label->text(), u"Language:"_s);
  }
  captureAcceptance(dialog, u"preferences-"_s + language);
  EXPECT_TRUE(label->isVisible());
  const auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_TRUE(combo->isVisible());
}

TEST(PreferencesLanguageTest, ChineseMainWindowRendersWithTranslatedMenus) {
  renderMainWindow(u"zh_CN"_s);
}

TEST(PreferencesLanguageTest, EnglishMainWindowRendersWithSourceMenus) {
  renderMainWindow(u"en_US"_s);
}

TEST(PreferencesLanguageTest, TraditionalMainWindowRendersWithTranslatedMenus) {
  renderMainWindow(u"zh_TW"_s);
}

void checkStreamingPauseToolTip(const QString& language, const QString& pause, const QString& resume) {
  const PJ::AppLanguage running(*qApp, language);
  ASSERT_EQ(running.catalogLoaded(), language != u"en_US"_s);
  PJ::LeftPanel panel;
  auto* button = panel.findChild<QPushButton*>(u"buttonStreamingPause"_s);
  ASSERT_NE(button, nullptr);
  EXPECT_FALSE(button->isChecked());
  EXPECT_EQ(button->toolTip(), pause);

  button->click();
  EXPECT_TRUE(button->isChecked());
  EXPECT_EQ(button->toolTip(), resume);

  button->click();
  EXPECT_FALSE(button->isChecked());
  EXPECT_EQ(button->toolTip(), pause);
}

TEST(PreferencesLanguageTest, ChineseStreamingPauseToolTip) {
  checkStreamingPauseToolTip(u"zh_CN"_s, u"暂停实时显示（继续接收数据）"_s, u"恢复实时显示"_s);
}

TEST(PreferencesLanguageTest, TraditionalStreamingPauseToolTip) {
  checkStreamingPauseToolTip(u"zh_TW"_s, u"暫停即時顯示（仍會接收資料）"_s, u"恢復即時顯示"_s);
}

TEST(PreferencesLanguageTest, EnglishStreamingPauseToolTip) {
  checkStreamingPauseToolTip(u"en_US"_s, u"Pause streaming"_s, u"Resume streaming"_s);
}

TEST(PreferencesLanguageTest, ChinesePreferencesRendersLanguageControls) {
  renderPreferences(u"zh_CN"_s);
}

TEST(PreferencesLanguageTest, EnglishPreferencesRendersLanguageControls) {
  renderPreferences(u"en_US"_s);
}

TEST(PreferencesLanguageTest, TraditionalPreferencesRendersLanguageControls) {
  renderPreferences(u"zh_TW"_s);
}

TEST(PreferencesLanguageTest, FreshProfileOffersThreeLanguagesWithARestartNotice) {
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  const auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  ASSERT_EQ(combo->count(), 3);
  EXPECT_EQ(combo->currentData().toString(), u"zh_CN"_s);
  EXPECT_EQ(combo->itemData(0).toString(), u"zh_CN"_s);
  EXPECT_EQ(combo->itemText(0), u"简体中文"_s);
  EXPECT_EQ(combo->itemData(1).toString(), u"zh_TW"_s);
  EXPECT_EQ(combo->itemText(1), u"繁體中文（台灣）"_s);
  EXPECT_EQ(combo->itemData(2).toString(), u"en_US"_s);
  EXPECT_EQ(combo->itemText(2), u"English"_s);
  const auto* notice = dialog.findChild<QLabel*>(u"labelLanguageRestart"_s);
  ASSERT_NE(notice, nullptr);
  EXPECT_FALSE(notice->text().isEmpty());
  EXPECT_EQ(notice->text(), u"Language changes take effect after restarting PlotJuggler."_s);
  dialog.accept();
  EXPECT_FALSE(QSettings().contains(PJ::AppLanguage::kPreferenceKey));
  EXPECT_EQ(PJ::AppLanguage::preferredLanguage(QSettings()), u"zh_CN"_s);
}

TEST(PreferencesLanguageTest, AcceptSavesNextLaunchLanguageWithoutRetranslatingTheSession) {
  const PJ::AppLanguage running(*qApp, u"zh_CN"_s);
  ASSERT_TRUE(running.catalogLoaded());
  PJ::Theme theme;
  {
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    combo->setCurrentIndex(combo->findData(u"en_US"_s));
    EXPECT_FALSE(QSettings().contains(PJ::AppLanguage::kPreferenceKey));
    dialog.accept();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"en_US"_s);
  EXPECT_EQ(qApp->property("interfaceLanguage").toString(), u"zh_CN"_s);
  EXPECT_NE(QCoreApplication::translate("PreferencesContent", "Language:"), u"Language:"_s);
  PJ::PreferencesDialog reopened(theme);
  const auto* combo = reopened.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_EQ(combo->currentData().toString(), u"en_US"_s);
}

TEST(PreferencesLanguageTest, EnglishToChineseTakesEffectOnlyOnNextLaunch) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"en_US"_s);
  PJ::Theme theme;
  {
    const PJ::AppLanguage running(*qApp, PJ::AppLanguage::preferredLanguage(QSettings()));
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    ASSERT_EQ(combo->currentData().toString(), u"en_US"_s);
    const int chinese_index = combo->findData(u"zh_CN"_s);
    ASSERT_GE(chinese_index, 0);
    combo->setCurrentIndex(chinese_index);
    EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"en_US"_s);
    dialog.accept();
    EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"zh_CN"_s);
    EXPECT_EQ(QCoreApplication::translate("PreferencesContent", "Language:"), u"Language:"_s);
  }
  const PJ::AppLanguage restarted(*qApp, PJ::AppLanguage::preferredLanguage(QSettings()));
  ASSERT_TRUE(restarted.catalogLoaded());
  PJ::PreferencesDialog reopened(theme);
  const auto* combo = reopened.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_EQ(combo->currentData().toString(), u"zh_CN"_s);
  EXPECT_NE(QCoreApplication::translate("PreferencesContent", "Language:"), u"Language:"_s);
}

TEST(PreferencesLanguageTest, OkKeepsASavedLanguageThisBuildDoesNotSupport) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"ja_JP"_s);
  QSettings().setValue(u"Preferences::precision"_s, 3);
  PJ::Theme theme;
  {
    PJ::PreferencesDialog dialog(theme);
    auto* precision = dialog.findChild<QWidget*>(u"scrubberFloatPrecision"_s);
    ASSERT_NE(precision, nullptr);
    EXPECT_TRUE(precision->setProperty("value", 5));
    dialog.accept();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"ja_JP"_s);
  EXPECT_EQ(QSettings().value(u"Preferences::precision"_s).toInt(), 5);
  // Explicitly selecting a supported language overwrites the unsupported stored value.
  {
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    combo->setCurrentIndex(combo->findData(u"zh_CN"_s));
    dialog.accept();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"zh_CN"_s);
}

TEST(PreferencesLanguageTest, CancelLeavesTheSavedLanguageAlone) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"en_US"_s);
  PJ::Theme theme;
  {
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    EXPECT_EQ(combo->currentData().toString(), u"en_US"_s);
    combo->setCurrentIndex(combo->findData(u"zh_CN"_s));
    dialog.reject();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"en_US"_s);
}

TEST(PreferencesLanguageTest, UnrelatedAcceptPreservesFutureLanguage) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"ja_JP"_s);
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  const auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_EQ(combo->currentData().toString(), u"en_US"_s);
  dialog.accept();
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"ja_JP"_s);
}

TEST(PreferencesLanguageTest, ExplicitSelectionReplacesFutureLanguageOnlyOnAccept) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"ja_JP"_s);
  PJ::Theme theme;
  {
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    const int traditional = combo->findData(u"zh_TW"_s);
    ASSERT_GE(traditional, 0);
    combo->setCurrentIndex(traditional);
    ASSERT_TRUE(QMetaObject::invokeMethod(combo, "activated", Qt::DirectConnection, Q_ARG(int, traditional)));
    dialog.reject();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"ja_JP"_s);
  {
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    const int traditional = combo->findData(u"zh_TW"_s);
    ASSERT_GE(traditional, 0);
    combo->setCurrentIndex(traditional);
    ASSERT_TRUE(QMetaObject::invokeMethod(combo, "activated", Qt::DirectConnection, Q_ARG(int, traditional)));
    dialog.accept();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"zh_TW"_s);
}

TEST(PreferencesLanguageTest, ExplicitSelectionCanSaveAlreadyDisplayedEnglishFallback) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"ja_JP"_s);
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  ASSERT_EQ(combo->currentData().toString(), u"en_US"_s);
  // QComboBox::activated is emitted for user selections even when the index is unchanged.
  ASSERT_TRUE(QMetaObject::invokeMethod(combo, "activated", Qt::DirectConnection, Q_ARG(int, combo->currentIndex())));
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"ja_JP"_s);
  dialog.accept();
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"en_US"_s);
}

TEST(PreferencesLanguageTest, CancelPreservesUnknownLanguageAfterReselectingEnglish) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"ja_JP"_s);
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  ASSERT_EQ(combo->currentData().toString(), u"en_US"_s);
  ASSERT_TRUE(QMetaObject::invokeMethod(combo, "activated", Qt::DirectConnection, Q_ARG(int, combo->currentIndex())));
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"ja_JP"_s);
  dialog.reject();
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"ja_JP"_s);
}

TEST(PreferencesLanguageTest, TraditionalChineseRoundTripAndCancel) {
  QSettings().setValue(PJ::AppLanguage::kPreferenceKey, u"zh_TW"_s);
  PJ::Theme theme;
  {
    const PJ::AppLanguage running(*qApp, u"en_US"_s);
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    EXPECT_EQ(combo->currentData().toString(), u"zh_TW"_s);
    combo->setCurrentIndex(combo->findData(u"zh_CN"_s));
    dialog.reject();
  }
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"zh_TW"_s);
  const PJ::AppLanguage restarted(*qApp, PJ::AppLanguage::preferredLanguage(QSettings()));
  ASSERT_TRUE(restarted.catalogLoaded());
  EXPECT_EQ(QCoreApplication::translate("PreferencesContent", "Theme:"), u"佈景主題："_s);
  PJ::PreferencesDialog reopened(theme);
  const auto* combo = reopened.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_EQ(combo->currentData().toString(), u"zh_TW"_s);
}

TEST(PreferencesLanguageTest, DynamicFontChangeUpdatesSelectorMinimumWidths) {
  struct RestoreApplicationFont {
    QFont original = qApp->font();
    ~RestoreApplicationFont() {
      QApplication::setFont(original);
    }
  } restore_font;
  QApplication::setFont(QFont(u"DejaVu Sans"_s, 8));
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  auto* splash = dialog.findChild<QWidget*>(u"splashMode"_s);
  ASSERT_NE(combo, nullptr);
  ASSERT_NE(splash, nullptr);
  dialog.resize(420, 300);
  dialog.show();
  QTest::qWait(20);
  const int initial_combo_min = combo->minimumWidth();
  const int initial_splash_min = splash->minimumWidth();
  // QSS sets pixel font-size on the dialog, so change the selector widgets' fonts directly to fire QEvent::FontChange.
  const QFont large_font(u"DejaVu Sans"_s, 18);
  combo->setFont(large_font);
  splash->setFont(large_font);
  QCoreApplication::processEvents();
  EXPECT_GT(combo->minimumWidth(), initial_combo_min);
  EXPECT_GE(combo->width(), combo->sizeHint().expandedTo(combo->minimumSizeHint()).width());
  EXPECT_GT(splash->minimumWidth(), initial_splash_min);
  EXPECT_GE(splash->width(), splash->sizeHint().expandedTo(splash->minimumSizeHint()).width());
  dialog.reject();
}

TEST(PreferencesLanguageTest, ColormapDisplayNamesTranslateWithoutChangingTokens) {
  {
    const PJ::AppLanguage english(*qApp, u"en_US"_s);
    EXPECT_EQ(PJ::colormapDisplayName(PJ::Colormap::kGrayscale), u"Grayscale"_s);
    EXPECT_EQ(QString::fromUtf8(PJ::colormapName(PJ::Colormap::kGrayscale)), u"Grayscale"_s);
    EXPECT_EQ(PJ::colormapToken(PJ::Colormap::kGrayscale), u"grayscale"_s);
  }
  {
    const PJ::AppLanguage simplified(*qApp, u"zh_CN"_s);
    EXPECT_EQ(PJ::colormapDisplayName(PJ::Colormap::kGrayscale), u"灰度"_s);
    EXPECT_EQ(QString::fromUtf8(PJ::colormapName(PJ::Colormap::kGrayscale)), u"Grayscale"_s);
    EXPECT_EQ(PJ::colormapToken(PJ::Colormap::kGrayscale), u"grayscale"_s);
  }
  {
    const PJ::AppLanguage traditional(*qApp, u"zh_TW"_s);
    EXPECT_EQ(PJ::colormapDisplayName(PJ::Colormap::kGrayscale), u"灰階"_s);
    EXPECT_EQ(QString::fromUtf8(PJ::colormapName(PJ::Colormap::kGrayscale)), u"Grayscale"_s);
    EXPECT_EQ(PJ::colormapToken(PJ::Colormap::kGrayscale), u"grayscale"_s);
  }
}

TEST(PreferencesLanguageTest, TraditionalChoicePersistsOnAcceptButNotOnCancel) {
  PJ::Theme theme;
  {
    const PJ::AppLanguage running(*qApp, u"en_US"_s);
    PJ::PreferencesDialog dialog(theme);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    ASSERT_NE(combo, nullptr);
    combo->setCurrentIndex(combo->findData(u"zh_TW"_s));
    dialog.accept();
    EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"zh_TW"_s);
    EXPECT_EQ(qApp->property("interfaceLanguage").toString(), u"en_US"_s);
    EXPECT_EQ(QCoreApplication::translate("PreferencesContent", "Language:"), u"Language:"_s);
  }
  const PJ::AppLanguage restarted(*qApp, PJ::AppLanguage::preferredLanguage(QSettings()));
  ASSERT_TRUE(restarted.catalogLoaded());
  EXPECT_EQ(restarted.language(), u"zh_TW"_s);
  PJ::PreferencesDialog reopened(theme);
  auto* combo = reopened.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_EQ(combo->currentData().toString(), u"zh_TW"_s);
  combo->setCurrentIndex(combo->findData(u"zh_CN"_s));
  reopened.reject();
  EXPECT_EQ(QSettings().value(PJ::AppLanguage::kPreferenceKey).toString(), u"zh_TW"_s);
}

TEST(PreferencesLanguageTest, SessionOverrideDoesNotChangeTheNextLaunchSelection) {
  const PJ::AppLanguage running(*qApp, u"en_US"_s);
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  const auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
  ASSERT_NE(combo, nullptr);
  EXPECT_EQ(combo->currentData().toString(), u"zh_CN"_s);
  EXPECT_EQ(qApp->property("interfaceLanguage").toString(), u"en_US"_s);
}

TEST(PreferencesLanguageTest, LanguageSelectorHonorsBothSizeHintsAcrossFonts) {
  struct RestoreApplicationFont {
    QFont original = qApp->font();
    ~RestoreApplicationFont() {
      QApplication::setFont(original);
    }
  } restore_font;
  for (const QFont& font :
       {restore_font.original, QFont(u"DejaVu Sans"_s, 9), QFont(u"DejaVu Sans"_s, 12),
        QFont(u"Liberation Sans"_s, 9)}) {
    SCOPED_TRACE(font.toString().toStdString());
    QApplication::setFont(font);
    SCOPED_TRACE(QFontInfo(qApp->font()).family().toStdString());
    for (const QString& requested : {u"en_US"_s, u"zh_CN"_s, u"zh_TW"_s}) {
      SCOPED_TRACE(requested.toStdString());
      const PJ::AppLanguage running(*qApp, requested);
      PJ::Theme theme;
      PJ::PreferencesDialog dialog(theme);
      auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
      ASSERT_NE(combo, nullptr);
      dialog.resize(420, 300);
      dialog.show();
      QTest::qWait(20);

      // Compare against a freshly populated control as well as Qt's cached
      // minimum: a cached empty-model hint can be wider OR narrower than text.
      PJ::ComboBox populated(combo->parentWidget());
      populated.setObjectName(combo->objectName());
      populated.setFont(combo->font());
      populated.setSizeAdjustPolicy(combo->sizeAdjustPolicy());
      for (int index = 0; index < combo->count(); ++index) {
        populated.addItem(combo->itemText(index), combo->itemData(index));
      }
      populated.ensurePolished();
      EXPECT_GE(combo->width(), combo->minimumSizeHint().width());
      EXPECT_GE(combo->width(), populated.sizeHint().expandedTo(populated.minimumSizeHint()).width());
      dialog.reject();
    }
  }
}

TEST(PreferencesLanguageTest, TelemetryLinksFitAtDefaultAndMinimumSizes) {
  for (const QString& requested : {u"en_US"_s, u"zh_CN"_s, u"zh_TW"_s}) {
    SCOPED_TRACE(requested.toStdString());
    const PJ::AppLanguage running(*qApp, requested);
    EXPECT_EQ(running.catalogLoaded(), requested != u"en_US"_s);
    // The previous dialog saves its last size on destruction.
    QSettings().remove(u"Preferences::dialog_geometry"_s);
    PJ::Theme theme;
    PJ::PreferencesDialog dialog(theme);
    dialog.showPage(PJ::PreferencesDialog::kAppearancePage);
    auto* scroll = dialog.findChild<QScrollArea*>(u"appearanceScrollArea"_s);
    ASSERT_NE(scroll, nullptr);
    dialog.show();
    for (const bool minimum : {false, true}) {
      SCOPED_TRACE(minimum ? "minimum" : "default");
      if (minimum) {
        dialog.resize(dialog.minimumSize());
      }
      QTest::qWait(20);
      for (const QString& name : {u"labelTelemetry"_s, u"labelUsageStats"_s}) {
        SCOPED_TRACE(name.toStdString());
        auto* label = scroll->findChild<QLabel*>(name);
        ASSERT_NE(label, nullptr);
        scroll->ensureWidgetVisible(label, 0, 0);
        QCoreApplication::processEvents();
        EXPECT_TRUE(label->isVisible());
        EXPECT_TRUE(label->wordWrap());
        const int required = label->heightForWidth(label->width());
        EXPECT_GT(required, 0);
        EXPECT_GE(label->height(), required) << "width=" << label->width();
        const QRect rect(label->mapTo(scroll->viewport(), QPoint()), label->size());
        EXPECT_TRUE(scroll->viewport()->rect().contains(rect));
      }
    }
    dialog.reject();
  }
}

TEST(PreferencesLanguageTest, AppearanceLabelsFitAcrossLanguagesAndWindowSizes) {
  for (const QString& requested : {u"en_US"_s, u"zh_CN"_s, u"zh_TW"_s}) {
    SCOPED_TRACE(requested.toStdString());
    const PJ::AppLanguage running(*qApp, requested);
    ASSERT_EQ(running.catalogLoaded(), requested != u"en_US"_s);
    PJ::Theme theme;
    PJ::PreferencesDialog dialog(theme);
    dialog.setStyleSheet(theme.expandedQss());
    auto* page = dialog.findChild<QWidget*>(u"pageAppearance"_s);
    ASSERT_NE(page, nullptr);
    const auto* language = page->findChild<QLabel*>(u"labelLanguage"_s);
    const auto* combo = page->findChild<PJ::ComboBox*>(u"languageCombo"_s);
    const auto* toggle = page->findChild<QWidget*>(u"themeToggle"_s);
    ASSERT_NE(language, nullptr);
    ASSERT_NE(combo, nullptr);
    ASSERT_NE(toggle, nullptr);
    dialog.show();
    for (const QSize& size : {QSize(560, 400), QSize(646, 512), dialog.minimumSize()}) {
      dialog.resize(size);
      QCoreApplication::processEvents();
      SCOPED_TRACE(::testing::Message() << dialog.width() << "x" << dialog.height());
      ASSERT_TRUE(page->isVisible());
      EXPECT_EQ(combo->height(), toggle->height());
      if (size.width() >= 560) {
        EXPECT_NEAR(language->geometry().center().y(), combo->geometry().center().y(), 1);
        EXPECT_EQ(combo->x(), toggle->x());
      }
      // A scrollable page can still clip a wrapped label inside its own row.
      for (const auto* label : page->findChildren<QLabel*>(Qt::FindDirectChildrenOnly)) {
        if (!label->isVisible()) {
          continue;
        }
        SCOPED_TRACE(label->objectName().toStdString());
        if (label->wordWrap()) {
          EXPECT_GE(label->height(), label->heightForWidth(label->width()));
        } else {
          EXPECT_GE(label->width(), label->sizeHint().width());
          EXPECT_GE(label->height(), label->sizeHint().height());
        }
      }
    }
    const QString link = u"href=\"https://github.com/PlotJuggler/PlotJuggler/blob/main/docs/TELEMETRY.md#"_s;
    for (const QString& name : {u"labelTelemetry"_s, u"labelUsageStats"_s}) {
      SCOPED_TRACE(name.toStdString());
      const auto* label = page->findChild<QLabel*>(name);
      ASSERT_NE(label, nullptr);
      ASSERT_TRUE(label->isVisible());
      EXPECT_EQ(label->textFormat(), Qt::RichText);
      const QString anchor = name == u"labelTelemetry"_s ? u"what-is-sent"_s : u"daily-usage-report"_s;
      EXPECT_TRUE(label->text().contains(link + anchor + u'"'));
    }
    dialog.reject();
  }
}

TEST(PreferencesLanguageTest, MinimumSizeKeepsTranslatedAppearanceControlsReachable) {
  for (const QString& requested : {u"en_US"_s, u"zh_CN"_s, u"zh_TW"_s}) {
    SCOPED_TRACE(requested.toStdString());
    const PJ::AppLanguage running(*qApp, requested);
    EXPECT_EQ(running.catalogLoaded(), requested != u"en_US"_s);
    PJ::Theme theme;
    PJ::PreferencesDialog dialog(theme);
    // The upstream width floor follows the widest page's controls. Exercise
    // the actual minimum while retaining the 300 px scrolling-height contract.
    const QSize minimum = dialog.minimumSize();
    ASSERT_GE(minimum.width(), 420);
    ASSERT_EQ(minimum.height(), 300);
    dialog.resize(420, 300);
    dialog.show();
    QTest::qWait(20);
    ASSERT_EQ(dialog.size(), minimum);
    auto* pages = dialog.findChild<QStackedWidget*>(u"pagesStack"_s);
    auto* scroll = dialog.findChild<QScrollArea*>(u"appearanceScrollArea"_s);
    auto* label = dialog.findChild<QLabel*>(u"labelLanguage"_s);
    auto* combo = dialog.findChild<PJ::ComboBox*>(u"languageCombo"_s);
    auto* notice = dialog.findChild<QLabel*>(u"labelLanguageRestart"_s);
    auto* mcp_toggle = dialog.findChild<QWidget*>(u"mcpServerToggle"_s);
    auto* last_control = dialog.findChild<QWidget*>(u"scrubberStreamingMemoryMiB"_s);
    auto* mcp_label = dialog.findChild<QLabel*>(u"labelMcpServer"_s);
    ASSERT_NE(pages, nullptr);
    ASSERT_NE(scroll, nullptr);
    ASSERT_NE(label, nullptr);
    ASSERT_NE(combo, nullptr);
    ASSERT_NE(notice, nullptr);
    ASSERT_NE(mcp_toggle, nullptr);
    ASSERT_NE(last_control, nullptr);
    ASSERT_NE(mcp_label, nullptr);
    EXPECT_TRUE(mcp_label->wordWrap());
    EXPECT_EQ(pages->widget(PJ::PreferencesDialog::kAppearancePage), scroll);
    dialog.showPage(PJ::PreferencesDialog::kPluginsPage);
    ASSERT_NE(pages->currentWidget(), nullptr);
    EXPECT_EQ(pages->currentWidget()->objectName(), u"pagePlugins"_s);
    dialog.showPage(PJ::PreferencesDialog::kAppearancePage);
    EXPECT_EQ(pages->currentWidget(), scroll);
    EXPECT_GE(combo->width(), combo->minimumSizeHint().width());
    EXPECT_GE(notice->height(), notice->heightForWidth(notice->width()));
    EXPECT_GE(mcp_label->height(), mcp_label->heightForWidth(mcp_label->width()));
    for (QWidget* control :
         {static_cast<QWidget*>(label), static_cast<QWidget*>(combo), static_cast<QWidget*>(notice),
          static_cast<QWidget*>(mcp_label), mcp_toggle, last_control}) {
      scroll->ensureWidgetVisible(control, 0, 0);
      QCoreApplication::processEvents();
      EXPECT_TRUE(control->isVisible());
      const QRect visible_rect(control->mapTo(scroll->viewport(), QPoint(0, 0)), control->size());
      EXPECT_TRUE(scroll->viewport()->rect().contains(visible_rect))
          << control->objectName().toStdString() << " rect=" << visible_rect.x() << "," << visible_rect.y() << ","
          << visible_rect.width() << "x" << visible_rect.height() << " viewport=" << scroll->viewport()->width() << "x"
          << scroll->viewport()->height();
    }
    dialog.reject();
  }
}

// Each discovered case gets a private settings file, like the other shell
// preference tests, without touching the user's actual application profile.
class LanguageSettingsEnvironment : public ::testing::Environment {
 public:
  void SetUp() override {
    if (!pj_app_test::isTestSuiteSelected("PreferencesLanguageTest")) {
      return;
    }
    if (!settings_dir_.isValid() || settings_dir_.path().isEmpty()) {
      qFatal("Cannot create private GUI test settings directory");
    }
    QCoreApplication::setOrganizationName(u"PlotJugglerTest"_s);
    QCoreApplication::setApplicationName(u"preferences_language_test"_s);
    QSettings::setDefaultFormat(QSettings::IniFormat);
    QSettings::setPath(QSettings::IniFormat, QSettings::UserScope, settings_dir_.path());
  }

 private:
  QTemporaryDir settings_dir_;
};

static auto* const kLanguageEnv = ::testing::AddGlobalTestEnvironment(new LanguageSettingsEnvironment);

}  // namespace

TEST(PreferencesLanguageTest, TelemetryDefaultsOffAndCancelDoesNotConsent) {
  QSettings settings;
  settings.remove(u"Preferences::send_anonymous_stats"_s);
  settings.remove(PJ::MainWindow::kUsageStatsKey);
  PJ::Theme theme;
  PJ::PreferencesDialog dialog(theme);
  auto* ping = dialog.findChild<PJ::ToggleSwitch*>(u"telemetryToggle"_s);
  auto* usage = dialog.findChild<PJ::ToggleSwitch*>(u"usageStatsToggle"_s);
  ASSERT_NE(ping, nullptr);
  ASSERT_NE(usage, nullptr);
  EXPECT_FALSE(ping->isChecked());
  EXPECT_FALSE(usage->isChecked());
  ping->setChecked(true, false);
  usage->setChecked(true, false);
  dialog.reject();
  EXPECT_FALSE(settings.value(u"Preferences::send_anonymous_stats"_s, false).toBool());
  EXPECT_FALSE(settings.value(PJ::MainWindow::kUsageStatsKey, false).toBool());
}

TEST(PreferencesLanguageTest, TelemetryConsentPersistsOnlyAfterAcceptAndCanBeRevoked) {
  PJ::Theme theme;
  for (const bool consent : {true, false}) {
    PJ::PreferencesDialog dialog(theme);
    auto* ping = dialog.findChild<PJ::ToggleSwitch*>(u"telemetryToggle"_s);
    auto* usage = dialog.findChild<PJ::ToggleSwitch*>(u"usageStatsToggle"_s);
    ASSERT_NE(ping, nullptr);
    ASSERT_NE(usage, nullptr);
    ping->setChecked(consent, false);
    usage->setChecked(consent, false);
    dialog.accept();
    EXPECT_EQ(QSettings().value(u"Preferences::send_anonymous_stats"_s).toBool(), consent);
    EXPECT_EQ(QSettings().value(PJ::MainWindow::kUsageStatsKey).toBool(), consent);
    PJ::PreferencesDialog reopened(theme);
    EXPECT_EQ(reopened.findChild<PJ::ToggleSwitch*>(u"telemetryToggle"_s)->isChecked(), consent);
    EXPECT_EQ(reopened.findChild<PJ::ToggleSwitch*>(u"usageStatsToggle"_s)->isChecked(), consent);
  }
}
