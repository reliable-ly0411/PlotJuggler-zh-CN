// SPDX-License-Identifier: MPL-2.0
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, '../packaging/installer/packages/io.plotjuggler.application/meta/installscript.qs'), 'utf8');

function fixture(mode) {
  const signals = {};
  const connect = key => ({connect: (receiver, slot) => signals[key] = slot.bind(receiver)});
  let maintained = true;
  let target = "C:/test's @safe@ 中文";
  const events = [];
  const page = {
    complete: true, warning: {setText: text => page.message = text}, description: {setText() {}},
    targetDirectory: {textChanged: connect('changed'), setText(text) { this.text = text; signals.changed(); }},
    targetChooser: {released: connect('choose')},
  };
  const context = {
    component: {loaded: connect('loaded'), setValue() {}, userInterface: () =>
      ({language: {count: 3}, applyLanguage: {clicked: connect('language')}})},
    QInstaller: {ComponentSelection: 3, TargetDirectory: 2},
    gui: {pageWidgetByObjectName: () => page, pageById: () => ({entered: connect('components')}),
          rejectWithoutPrompt: () => events.push('quit')},
    qsTranslate: (_, text) => text, QFileDialog: {getExistingDirectory: () => 'C:/empty'},
    installer: {
      isInstaller: () => mode !== 'maintenance', isCommandLineInstance: () => mode === 'cli',
      setDefaultPageVisible() {}, addWizardPage: (_, name) => events.push(name),
      value: key => key === 'TargetDir' ? target : 'zh_CN',
      setValue: (key, value) => { if (key === 'TargetDir') target = value; },
      fileExists: file => !file.startsWith('C:/empty') && (maintained || !file.endsWith('/maintenancetool.exe')),
      execute: () => assert.fail('directory selection must never execute a process'),
    },
  };
  vm.createContext(context);
  vm.runInContext(source, context);
  new context.Component();
  signals.loaded();
  return {signals, page, events, target: () => target, setInstalled: value => maintained = value};
}
for (const mode of ['maintenance', 'cli']) {
  const {events, signals} = fixture(mode);
  assert.deepEqual(events, []);
  assert.deepEqual(Object.keys(signals), ['loaded']);
}
const {signals, page, events, target, setInstalled} = fixture('gui');
assert.equal(page.complete, false, 'Next must be disabled for an existing installation on load');
assert.match(page.message, /Uninstall it first/);
signals.choose();
assert.equal(target(), 'C:/empty');
assert.equal(page.complete, true);
assert.equal(page.message, '');
page.targetDirectory.setText('C:/existing');
assert.equal(page.complete, false);
setInstalled(false);
page.targetDirectory.setText('C:/ordinary');
assert.equal(page.complete, true);
assert.match(page.message, /wiped on uninstall/);
signals.components();
assert.deepEqual(events, ['TargetWidget', 'LanguageWidget']);
setInstalled(true); // Maintenance tool appeared after the last textChanged event.
signals.components();
assert.deepEqual(events, ['TargetWidget', 'LanguageWidget', 'quit']);
