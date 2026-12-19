// SPDX-License-Identifier: MPL-2.0
#include <QCoreApplication>
#include <QDebug>
#include <QFile>
#include <QJSEngine>

int main(int argc, char** argv) {
  QCoreApplication app(argc, argv);
  QFile source(QString::fromUtf8(PJ_INSTALLER_SCRIPT_PATH));
  if (!source.open(QFile::ReadOnly)) {
    qCritical() << "Cannot read production installer script";
    return 1;
  }
  QJSEngine engine;
  auto result = engine.evaluate(QString::fromUtf8(source.readAll()));
  if (!result.isError()) {
    result = engine.evaluate(QString::fromUtf8(R"JS(
function equal(actual, expected) {
    if (JSON.stringify(actual) !== JSON.stringify(expected))
        throw new Error('Installer script mismatch: ' + JSON.stringify(actual));
}
var input = ['setup.exe', '--verbose', '--lang', 'zh_CN', '--script', 'controller.qs',
             '--cache-path', 'C:/cache', 'Marker=中文 space user@example.test',
             '--root', 'C:/old', 'TargetDir=C:/old'];
var original = JSON.stringify(input);
equal(restartArguments(input, 'en_US', 'C:/new 中文'),
      ['--lang', 'en_US', '--verbose', '--script', 'controller.qs', '--cache-path',
       'C:/cache', 'Marker=中文 space user@example.test', '--root', 'C:/new 中文',
       'TargetDir=C:/new 中文']);
if (JSON.stringify(input) !== original) throw new Error('Original argv mutated');
equal(restartArguments(['setup.exe', '--lang=en_US', '-t=old', '--', 'literal'],
                       'zh_CN', 'C:/chosen'),
      ['--lang', 'zh_CN', '-t=C:/chosen', '--', 'literal', 'TargetDir=C:/chosen']);
equal(restartArguments(['setup.exe'], 'zh_CN', 'C:/new'),
      ['--lang', 'zh_CN', 'TargetDir=C:/new']);
// No actual processes or filesystem writes. Exercise the dynamic page and
// check for a maintenance tool appearing after directory selection.
var events = [], installed = true, warning = '';
var gui = {rejectWithoutPrompt: function() { events.push('quit'); }};
function qsTranslate(context, text) { return text; }
var installer = {
    value: function() { return 'C:/fixture'; },
    setValue: function(name, value) { equal([name, value], ['TargetDir', 'C:/fixture']); },
    fileExists: function(path) { return path === 'C:/fixture' || installed; },
    execute: function() { throw new Error('Unexpected process'); }
};
targetDirectoryPage = {
    targetDirectory: {text: 'C:/fixture'},
    warning: {setText: function(value) { warning = value; }}
};
Component.prototype.targetDirectoryChanged();
equal(targetDirectoryPage.complete, false);
if (warning.indexOf('Uninstall it first') < 0) throw new Error('Missing removal guidance');
installed = false;
Component.prototype.targetDirectoryChanged();
equal(targetDirectoryPage.complete, true);
Component.prototype.componentSelectionPageEntered();
equal(events, []);
installed = true;
Component.prototype.componentSelectionPageEntered();
equal(events, ['quit']);
)JS"));
  }
  if (result.isError()) {
    qCritical().noquote() << result.toString();
    return 1;
  }
  qInfo() << "PASS: production restart argv and target safety in Qt QJSEngine (not Node)";
  return 0;
}
