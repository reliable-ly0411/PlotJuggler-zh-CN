// SPDX-License-Identifier: MPL-2.0
// Script-level tests only: native IFW/PowerShell UI remains a Windows test.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const script = fs.readFileSync(path.join(__dirname, '../packaging/installer/packages/io.plotjuggler.application/meta/installscript.qs'), 'utf8');
// Exact unknown-variable behavior of IFW PackageManagerCoreData::replaceVariables.
function ifwReplaceVariables(value) { return value.replace(/@[^@]*@/g, ''); }
function decodeTransport(args) {
  assert.equal(args.at(-2), '-EncodedCommand');
  const transmitted = ifwReplaceVariables(args.at(-1));
  assert.equal(transmitted, args.at(-1));
  return Buffer.from(transmitted, 'base64').toString('utf16le');
}
function fixture(currentLanguage, selection, succeeds = true, probeResult = [JSON.stringify({pid:4321, argv:['setup.exe', '--lang=en_US', '--proxy', 'http://user:pass@host/', 'Extra=quote"value', '--root', 'C:/old']}), 0]) {
  const events = [], logs = [];
  const widget = { language: { currentIndex: selection }, applyLanguage: { enabled: true } };
  const context = {
    console: { log: message => logs.push(message) },
    component: { userInterface: () => widget },
    installer: {
      value: key => ({ UILanguage: currentLanguage, InstallerFilePath: "C:/My Folder/it's safe; & setup.exe", TargetDir: 'C:/chosen folder/中文' })[key],
      environmentVariable: () => 'C:/Windows',
      execute: (program, args) => { widget.probeTransport = args.at(-1); widget.probe = decodeTransport(args); return probeResult; },
      executeDetached: (program, args) => { decodeTransport(args); events.push({ program, args }); return succeeds; },
    },
    gui: { rejectWithoutPrompt: () => events.push('exit') },
    qsTranslate: (context, source) => source,
    QMessageBox: { warning: () => events.push('warning') },
  };
  vm.createContext(context);
  vm.runInContext(script, context);
  context.Component.prototype.applyLanguage();
  return { events, widget, logs };
}
for (const [current, selection, expected] of [['en_US', 0, 'zh_CN'], ['zh_CN', 1, 'en_US']]) {
  const { events, widget } = fixture(current, selection);
  assert.equal(events.length, 2);
  assert.equal(events[1], 'exit');
  assert.equal(widget.applyLanguage.enabled, false);
  assert.match(events[0].program, /System32\/WindowsPowerShell\/v1.0\/powershell.exe$/);
  const command = decodeTransport(events[0].args);
  assert.ok(command.includes("'C:/My Folder/it''s safe; & setup.exe'"));
  assert.ok(command.includes('"--lang" "' + expected + '"'));
  assert.ok(command.includes('"--proxy" "http://user:pass@host/"'));
  assert.ok(command.includes('"--root" "C:/chosen folder/中文"'));
  assert.ok(command.includes('"TargetDir=C:/chosen folder/中文"'));
  assert.ok(!command.includes('--lang=en_US'));
  assert.ok(widget.probe.includes('$child.ParentProcessId'));
  assert.ok(widget.probe.includes('$parent.ExecutablePath'));
  assert.ok(widget.probe.includes('CommandLineToArgvW'));
  assert.ok(widget.probe.includes('GetLongPathName'));
  assert.ok(widget.probe.includes('if (!$length -or $length -ge 32768)'));
  assert.ok(widget.probe.includes('(Resolve-PJLongPath $parent.ExecutablePath)'));
  assert.ok(command.indexOf('Wait-Process') < command.indexOf('Start-Process'));
  assert.ok(command.includes('-Timeout 30'));
}
assert.equal(fixture('zh_CN', 0).events.length, 0);
const failed = fixture('en_US', 0, false);
assert.equal(failed.events.at(-1), 'warning');
assert.equal(failed.widget.applyLanguage.enabled, true);
assert.ok(!failed.events.includes('exit'));

for (const probe of [[], ['', 1], ['secret-private-output', 0], ['0', 0], ['null', 0]]) {
  const denied = fixture('en_US', 0, true, probe);
  assert.deepEqual(denied.events, ['warning']);
  assert.equal(denied.widget.applyLanguage.enabled, true);
  assert.match(denied.logs.find(line => line.startsWith('PJ_LANGUAGE_PROBE:')), /^PJ_LANGUAGE_PROBE:exit=(missing|0|1);stdout=(true|false);json=(true|false);pid=(true|false);argv=(true|false)$/);
  assert.ok(!denied.logs.join(' ').includes('secret-private-output'));
}
for (const [isInstaller, isCli] of [[false, false], [true, true], [false, true]]) {
  const metadata = {};
  const context = { component: {setValue: (k, v) => { metadata[k] = v; }}, qsTranslate: (_, s) => s, installer: { isInstaller: () => isInstaller, isCommandLineInstance: () => isCli } };
  vm.createContext(context);
  vm.runInContext(script, context);
  // Display metadata also refreshes in maintenance/CLI; no GUI API is touched.
  context.Component.prototype.installerLoaded();
  assert.deepEqual(Object.keys(metadata).sort(), ["Description", "DisplayName"]);
}
console.log('Installer language switch script checks passed');

// Test Windows argument escaping independently of the shell grammar.
const quoting = {};
vm.createContext(quoting);
vm.runInContext(script, quoting);
assert.equal(quoting.quoteWindowsArgument(''), '""');
assert.equal(quoting.quoteWindowsArgument('a b'), '"a b"');
assert.equal(quoting.quoteWindowsArgument('a"b'), '"a' + '\\' + '"b"');
assert.equal(quoting.quoteWindowsArgument('x\\'), '"x' + '\\'.repeat(2) + '"');
assert.equal(quoting.quoteWindowsArgument('x\\"y'), '"x' + '\\'.repeat(3) + '"y"');
for (const invalid of [{pid:4321, argv:[]}, {pid:4321, argv:[1]}, {pid:'4321;evil', argv:['setup.exe']}]) {
  assert.deepEqual(fixture('en_US', 0, true, [JSON.stringify(invalid),0]).events, ['warning']);
}
assert.deepEqual(Array.from(quoting.restartArguments(['setup.exe','--lang','en_US','--lang=fr_FR','-t=old','TargetDir=old','--','literal'], 'zh_CN', 'C:/new')), ['--lang','zh_CN','-t=C:/new','--','literal','TargetDir=C:/new']);
// Original raw PowerShell is corrupted BEFORE the child runs: IFW eats from
// the array @ to the hashtable @ and leaves a scriptblock, explaining exit 0
// without the intended JSON output (also reproduced in the PowerShell test).
const rawProbe = fixture('en_US', 0).widget.probe;
const corruptedProbe = ifwReplaceVariables(rawProbe);
assert.notEqual(corruptedProbe, rawProbe);
assert.ok(!corruptedProbe.includes('for ($i=0; $i -lt $count; $i++)'));
assert.ok(corruptedProbe.includes('$argv = { pid=$parent.ProcessId; argv=$argv }'));
for (const command of ['', 'x', 'xy', 'xyz', '中文 😀', '$x=@(); $json=@{argv=$x}',
                       "'http://user:pass@host/' '@TargetDir@' 'C:/a@b@c/'", rawProbe]) {
  const encoded = quoting.encodePowerShellCommand(command);
  assert.equal(encoded, Buffer.from(command, 'utf16le').toString('base64'));
  assert.equal(ifwReplaceVariables(encoded), encoded);
  assert.equal(Buffer.from(encoded, 'base64').toString('utf16le'), command);
}
console.log('IFW variable-substitution transport regression checks passed');
// Optional real PowerShell parse/control-flow test; no GUI is launched.
const cp = require('node:child_process'), os = require('node:os');
// A missing optional runtime may skip on non-Windows hosts; a runtime that
// exists but hangs or fails must fail the test rather than hide native checks.
function checkedPowerShellSpawn(program, args, options, allowMissing = false, spawn = cp.spawnSync) {
  const result = spawn(program, args, options);
  if (allowMissing && result.error && result.error.code === 'ENOENT') return null;
  assert.ifError(result.error);
  assert.equal(result.status, 0, (result.stdout || '') + (result.stderr || ''));
  return result;
}
// Exercise watchdog/error classification without waiting for real timeouts.
const missingRuntime = Object.assign(new Error('runtime missing'), {code: 'ENOENT'});
const runtimeTimeout = Object.assign(new Error('runtime timed out'), {code: 'ETIMEDOUT'});
for (const allowMissing of [false, true]) {
  assert.throws(() => checkedPowerShellSpawn('shell', [], {}, allowMissing, () => ({error: runtimeTimeout})));
  assert.throws(() => checkedPowerShellSpawn('shell', [], {}, allowMissing, () => ({status: 1, stderr: 'probe failed'})));
}
assert.throws(() => checkedPowerShellSpawn('shell', [], {}, false, () => ({error: missingRuntime})));
assert.equal(checkedPowerShellSpawn('shell', [], {}, true, () => ({error: missingRuntime})), null);
const spawnSuccess = {status: 0, stdout: 'ok', stderr: ''};
assert.equal(checkedPowerShellSpawn('shell', [], {timeout: 30000}, false,
  (_, __, options) => { assert.equal(options.timeout, 30000); return spawnSuccess; }), spawnSuccess);
const shell = process.platform === 'win32' ? 'powershell.exe' : 'pwsh';
// Run the real fixture directly: a separate exit-0 probe duplicates cold
// startup and can time out before any useful validation has run.
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'restart test '));
try {
  const result = fixture('en_US', 0);
  const data = path.join(dir, 'fixture.json');
  fs.writeFileSync(data, JSON.stringify({probe:result.widget.probe, command:decodeTransport(result.events[0].args), probeTransport:result.widget.probeTransport, commandTransport:result.events[0].args.at(-1)}));
  const run = checkedPowerShellSpawn(shell, ['-NoProfile','-NonInteractive','-File',path.join(__dirname,'test_installer_restart.ps1'),'-FixturePath',data], {encoding:'utf8',timeout:30000}, process.platform !== 'win32');
  if (run) console.log(run.stdout.trim());
  else console.log('SKIP: PowerShell runtime unavailable');
} finally { fs.rmSync(dir,{recursive:true,force:true}); }

// IFW 4.10 Component::languageChanged -> ScriptEngine::callScriptMethod extracts
// retranslateUi then QJSValue::call(arguments), not callWithInstance(context).
// Exercise detached/global and foreign native-like receivers, not only method
// calls on Component.prototype (which hid the production failure).
for (const receiver of ['detached', 'native-like', 'script-instance']) {
  const values = {}, shown = {}, metadata = {};
  let language = 'zh_CN', existing = false, maintained = false;
  const translations = {
    'PlotJuggler 4 zh-CN': 'PlotJuggler 4 简体中文版',
    'Install PlotJuggler 4 zh-CN with its bundled Qt, FFmpeg and Python runtime.': '安装 PlotJuggler 4 简体中文版及随附的 Qt、FFmpeg 和 Python 运行库。',
    'Choose Installation Directory': '选择安装目录',
    'Please select where PlotJuggler 4 will be installed:': '请选择 PlotJuggler 4 的安装位置：',
  };
  const context = {
    component: {setValue: (key, value) => { metadata[key] = value; }},
    installer: {
      fileExists: name => name.endsWith('/maintenancetool.exe') ? maintained : existing,
      setValue: (key, value) => { values[key] = value; },
    },
    qsTranslate: (_, source) => language === 'zh_CN' ? (translations[source] || '中文:' + source) : source,
  };
  vm.createContext(context);
  vm.runInContext(script, context);
  const hook = context.Component.prototype.retranslateUi;
  const invoke = () => receiver === 'detached' ? hook() : hook.call(receiver === 'native-like' ? Object.create(null) : Object.create(context.Component.prototype));
  invoke(); // The reserved hook is safe before a GUI page exists.
  assert.equal(metadata.DisplayName, 'PlotJuggler 4 简体中文版');
  assert.equal(metadata.Description, translations['Install PlotJuggler 4 zh-CN with its bundled Qt, FFmpeg and Python runtime.']);
  context.targetDirectoryPage = {
    targetDirectory: {text: 'C:/isolated 中文 target'},
    description: {setText: text => { shown.description = text; }},
    warning: {setText: text => { shown.warning = text; }},
  };
  invoke();
  assert.equal(context.targetDirectoryPage.windowTitle, '选择安装目录');
  assert.equal(shown.description, '请选择 PlotJuggler 4 的安装位置：');
  assert.equal(shown.warning, '');
  assert.equal(values.TargetDir, 'C:/isolated 中文 target');
  existing = true;
  invoke();
  assert.match(shown.warning, /中文:.*existing directory/);
  maintained = true;
  invoke();
  assert.match(shown.warning, /中文:.*Uninstall it first/);
  assert.equal(context.targetDirectoryPage.complete, false);
  language = 'en_US';
  context.targetDirectoryPage.targetDirectory.text = 'C:/another isolated target';
  invoke();
  assert.equal(context.targetDirectoryPage.windowTitle, 'Choose Installation Directory');
  assert.equal(shown.description, 'Please select where PlotJuggler 4 will be installed:');
  assert.equal(metadata.DisplayName, 'PlotJuggler 4 zh-CN');
  assert.equal(metadata.Description, 'Install PlotJuggler 4 zh-CN with its bundled Qt, FFmpeg and Python runtime.');
  assert.deepEqual(Object.keys(metadata).sort(), ['Description', 'DisplayName']);
  assert.ok(!shown.warning.startsWith('中文:'));
  assert.equal(values.TargetDir, 'C:/another isolated target');
}
console.log('Reserved IFW translation hook receiver regression checks passed');

// Non-target identity/path overrides survive both restart directions verbatim.
for (const language of ['en_US', 'zh_CN']) {
  const retained = ["DesktopDir=C:/isolated 中文 desktop", "StartMenuDir=C:/isolated menu's", "ProductUUID={12345678-1234-1234-1234-123456789abc}"];
  const args = quoting.restartArguments(['setup.exe', '--lang', 'en_US', ...retained, 'TargetDir=old'], language, 'new target');
  for (const value of retained) assert.equal(args.filter(arg => arg === value).length, 1);
  assert.equal(args.at(-1), 'TargetDir=new target');
}
