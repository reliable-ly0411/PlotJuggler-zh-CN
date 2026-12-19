// SPDX-License-Identifier: MPL-2.0
//
// PlotJuggler 4 IFW install script.
//
// Behavior:
// - Per-user target by default: %LOCALAPPDATA%\PlotJuggler4-zh-CN.
//   This script does not request elevation. IFW operations or a previous
//   installation's undo history may still require additional rights; those
//   administrator scenarios are not guaranteed by per-user registration.
// - Creates Start Menu + Desktop shortcuts on Windows.
// - A fresh GUI installation requires a directory without a maintenance tool.

var targetDirectoryPage = null;

function Component()
{
    component.loaded.connect(this, this.installerLoaded);
}

Component.prototype.isDefault = function()
{
    return true;
}

Component.prototype.createOperations = function()
{
    try {
        component.createOperations();
        if (systemInfo.productType === "windows") {
            component.addOperation("CreateShortcut",
                "@TargetDir@/bin/PlotJuggler4.exe",
                "@StartMenuDir@/PlotJuggler 4 zh-CN.lnk",
                "workingDirectory=@TargetDir@/bin", "iconId=0",
                "description=" + qsTranslate("PlotJugglerInstaller", "Launch PlotJuggler 4"));
            component.addOperation("CreateShortcut",
                "@TargetDir@/bin/PlotJuggler4.exe",
                "@DesktopDir@/PlotJuggler 4 zh-CN.lnk",
                "workingDirectory=@TargetDir@/bin", "iconId=0",
                "description=" + qsTranslate("PlotJugglerInstaller", "Launch PlotJuggler 4"));
        }
    } catch (e) {
        console.log(e);
    }
}

// Custom target-directory page — https://stackoverflow.com/a/46614107
Component.prototype.installerLoaded = function()
{
    retranslateComponentMetadata();
    // Updates run in the existing installation. CLI mode has no wizard.
    if (!installer.isInstaller() || installer.isCommandLineInstance())
        return;

    installer.setDefaultPageVisible(QInstaller.TargetDirectory, false);
    installer.addWizardPage(component, "TargetWidget", QInstaller.TargetDirectory);
    // IFW allocates dynamic pages downwards from the anchor. Register the
    // language page last so it appears before directory selection, after welcome.
    installer.addWizardPage(component, "LanguageWidget", QInstaller.TargetDirectory);
    var languageWidget = component.userInterface("LanguageWidget");
    languageWidget.language.currentIndex = installerLanguageIndex(installer.value("UILanguage"), languageWidget.language.count);
    languageWidget.applyLanguage.clicked.connect(this, this.applyLanguage);

    targetDirectoryPage = gui.pageWidgetByObjectName("DynamicTargetWidget");
    targetDirectoryPage.targetDirectory.textChanged.connect(this, this.targetDirectoryChanged);
    targetDirectoryPage.targetDirectory.setText(installer.value("TargetDir"));
    retranslateTargetDirectory();
    targetDirectoryPage.targetChooser.released.connect(this, this.targetChooserClicked);

    gui.pageById(QInstaller.ComponentSelection).entered.connect(this, this.componentSelectionPageEntered);
}

Component.prototype.targetChooserClicked = function()
{
    var dir = QFileDialog.getExistingDirectory("", targetDirectoryPage.targetDirectory.text);
    targetDirectoryPage.targetDirectory.setText(dir);
}

function updateTargetDirectory()
{
    var dir = targetDirectoryPage.targetDirectory.text;
    var exists = installer.fileExists(dir);
    var installed = exists && installer.fileExists(dir + "/maintenancetool.exe");
    targetDirectoryPage.complete = !installed;
    if (installed) {
        targetDirectoryPage.warning.setText(qsTranslate("PlotJugglerInstaller", "<p style=\"color: red\">PlotJuggler 4 is already installed here. Uninstall it first (Settings &gt; Apps &gt; Installed apps, or maintenancetool.exe in this directory, \"Remove all components\"), then run this setup again; or choose another directory.</p>"));
    }
    else if (exists) {
        targetDirectoryPage.warning.setText(qsTranslate("PlotJugglerInstaller", "<p style=\"color: red\">Installing into an existing directory. Its contents will be wiped on uninstall.</p>"));
    }
    else {
        targetDirectoryPage.warning.setText("");
    }
    installer.setValue("TargetDir", dir);
}

Component.prototype.targetDirectoryChanged = updateTargetDirectory;

Component.prototype.componentSelectionPageEntered = function()
{
    // A maintenance tool may have appeared since the last textChanged signal.
    var dir = installer.value("TargetDir");
    if (installer.fileExists(dir + "/maintenancetool.exe"))
        gui.rejectWithoutPrompt();
}

// Quote one Windows argv entry using CommandLineToArgvW/CRT backslash rules.
function quoteWindowsArgument(argument)
{
    return '"' + String(argument).replace(/(\\*)"/g, function(_, slashes) {
        return slashes + slashes + '\\' + '"';
    }).replace(/(\\+)$/g, function(slashes) { return slashes + slashes; }) + '"';
}

// Preserve the shipped two-choice behavior; only the prepared three-choice
// QA stage uses the normalized Traditional locale aliases.
function installerLanguageIndex(locale, count)
{
    var raw = String(locale);
    if (count < 3)
        return raw.indexOf("zh") === 0 ? 0 : 1;
    var normalized = raw.replace(/-/g, "_");
    if (/^zh_(TW|HK|MO|Hant)(_|$)/i.test(normalized))
        return 2;
    return /^zh(_|$)/i.test(normalized) ? 0 : 1;
}

function installerLanguageForIndex(index, count)
{
    if (index === 0)
        return "zh_CN";
    if (index === 2 && count >= 3)
        return "zh_TW";
    return "en_US";
}

function restartArguments(originalArgv, language, target)
{
    var result = ["--lang", language];
    var options = true;
    for (var i = 1; i < originalArgv.length; ++i) {
        var argument = originalArgv[i];
        if (argument === "--") { options = false; result.push(argument); continue; }
        if (argument.indexOf("TargetDir=") === 0) continue;
        if (!options) { result.push(argument); continue; }
        if (argument === "--lang") { ++i; continue; }
        if (argument.indexOf("--lang=") === 0)
            continue;
        if (argument === "--root" || argument === "-t") {
            result.push(argument, target); ++i; continue;
        }
        if (argument.indexOf("--root=") === 0 || argument.indexOf("-t=") === 0) {
            result.push(argument.substring(0, argument.indexOf("=") + 1) + target); continue;
        }
        result.push(argument);
    }
    result.push("TargetDir=" + target);
    return result;
}

// IFW expands every @name@ pair in execute/executeDetached arguments, even
// inside PowerShell @() / @{} syntax or user argv. UTF-16LE Base64 is the native
// -EncodedCommand protocol and contains no @, so the transport is lossless.
function encodePowerShellCommand(command)
{
    var alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    var bytes = [];
    for (var i = 0; i < command.length; ++i) {
        var code = command.charCodeAt(i);
        bytes.push(code & 255, code >>> 8);
    }
    var encoded = "";
    for (var j = 0; j < bytes.length; j += 3) {
        var value = (bytes[j] << 16) | ((bytes[j + 1] || 0) << 8) | (bytes[j + 2] || 0);
        encoded += alphabet.charAt((value >>> 18) & 63) + alphabet.charAt((value >>> 12) & 63);
        encoded += j + 1 < bytes.length ? alphabet.charAt((value >>> 6) & 63) : "=";
        encoded += j + 2 < bytes.length ? alphabet.charAt(value & 63) : "=";
    }
    return encoded;
}

// IFW's documented <key=value> positional arguments restore TargetDir. Other
// real startup arguments are retained, including proxy/offline options.
Component.prototype.applyLanguage = function()
{
    console.log("PJ_LANGUAGE_RESTART:clicked");
    var widget = component.userInterface("LanguageWidget");
    var language = installerLanguageForIndex(widget.language.currentIndex, widget.language.count);
    if (installer.value("UILanguage") === language)
        return;
    var executable = installer.value("InstallerFilePath").replace(/'/g, "''");
    var target = installer.value("TargetDir");
    var powershell = installer.environmentVariable("SystemRoot") + "/System32/WindowsPowerShell/v1.0/powershell.exe";
    // Read only this synchronous child's actual parent. Never accept argv from
    // a process-name search or caller-provided PID. Access/parse failures keep UI.
    var probeCommand = "$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'; " +
        "$child = Get-CimInstance Win32_Process -Filter ('ProcessId=' + $PID); " +
        "$parent = Get-CimInstance Win32_Process -Filter ('ProcessId=' + $child.ParentProcessId); " +
        "Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public static class PJInstallerArgv { " +
        "[DllImport(\"shell32.dll\", CharSet=CharSet.Unicode, SetLastError=true)] public static extern IntPtr CommandLineToArgvW(string text, out int count); " +
        "[DllImport(\"kernel32.dll\")] public static extern IntPtr LocalFree(IntPtr memory); " +
        "[DllImport(\"kernel32.dll\", CharSet=CharSet.Unicode, SetLastError=true)] public static extern uint GetLongPathName(string path, System.Text.StringBuilder result, uint size); }'; " +
        "function Resolve-PJLongPath([string]$path) { $buffer=New-Object Text.StringBuilder 32768; " +
        "$length=[PJInstallerArgv]::GetLongPathName([IO.Path]::GetFullPath($path), $buffer, 32768); " +
        "if (!$length -or $length -ge 32768) { throw 'Parent identity mismatch: path resolution failed' }; return $buffer.ToString() }; " +
        "if (!$parent.ExecutablePath -or !$parent.CommandLine -or " +
        "![String]::Equals((Resolve-PJLongPath $parent.ExecutablePath), (Resolve-PJLongPath '" + executable + "'), [StringComparison]::OrdinalIgnoreCase)) { throw 'Parent identity mismatch' }; " +
        "$count = 0; $memory = [PJInstallerArgv]::CommandLineToArgvW($parent.CommandLine, [ref]$count); " +
        "if ($memory -eq [IntPtr]::Zero -or $count -lt 1) { throw 'Invalid parent argv' }; " +
        "try { $argv = @(); for ($i=0; $i -lt $count; $i++) { $argv += [Runtime.InteropServices.Marshal]::PtrToStringUni([Runtime.InteropServices.Marshal]::ReadIntPtr($memory, $i * [IntPtr]::Size)) }; " +
        "$json = @{ pid=$parent.ProcessId; argv=$argv } | ConvertTo-Json -Compress -Depth 4; " +
        "[regex]::Replace($json, '[^\\x00-\\x7F]', { param($m) '\\u{0:x4}' -f [int][char]$m.Value }) " +
        "} finally { [void][PJInstallerArgv]::LocalFree($memory) }";
    var probe = installer.execute(powershell, ["-NoProfile", "-NonInteractive", "-WindowStyle", "Hidden", "-EncodedCommand", encodePowerShellCommand(probeCommand)]);
    var parent = null;
    var parsedJson = false;
    try {
        if (probe.length === 2 && probe[1] === 0) {
            parent = JSON.parse(String(probe[0]));
            parsedJson = true;
        }
    } catch (_) {}
    var validPid = parent !== null && /^[1-9][0-9]*$/.test(String(parent.pid));
    var validArray = parent !== null && parent.argv instanceof Array;
    // Fixed metadata only: never log the JSON, raw command line or error text.
    console.log("PJ_LANGUAGE_PROBE:exit=" + (probe.length === 2 ? probe[1] : "missing") +
        ";stdout=" + (probe.length === 2 && String(probe[0]).length > 0) +
        ";json=" + parsedJson + ";pid=" + validPid + ";argv=" + validArray);
    if (!validPid || !validArray || parent.argv.length === 0 || !target) {
        var reason = probe.length !== 2 || probe[1] !== 0 ? "probe-execute" :
            !parsedJson ? "probe-json" : !validPid ? "probe-pid" : !validArray || parent.argv.length === 0 ? "probe-argv" : "probe-target";
        if (String(probe[0]).indexOf("Parent identity mismatch") !== -1) reason = "probe-identity";
        this.languageRestartFailed(reason);
        return;
    }
    for (var i = 0; i < parent.argv.length; ++i) {
        if (typeof parent.argv[i] !== "string") { this.languageRestartFailed("invalid-argv"); return; }
    }
    var newArgv = restartArguments(parent.argv, language, target);
    var quoted = [];
    for (var j = 0; j < newArgv.length; ++j) quoted.push(quoteWindowsArgument(newArgv[j]));
    var command = "$ErrorActionPreference = 'Stop'; " +
        "Wait-Process -Id " + parent.pid + " -Timeout 30 -ErrorAction SilentlyContinue; " +
        "if (Get-Process -Id " + parent.pid + " -ErrorAction SilentlyContinue) { exit 1 }; " +
        "Start-Process -FilePath '" + executable + "' -ArgumentList '" + quoted.join(" ").replace(/'/g, "''") + "'";
    if (installer.executeDetached(powershell, ["-NoProfile", "-NonInteractive", "-WindowStyle", "Hidden", "-EncodedCommand", encodePowerShellCommand(command)])) {
        console.log("PJ_LANGUAGE_RESTART:helper-started");
        widget.applyLanguage.enabled = false;
        gui.rejectWithoutPrompt();
    } else {
        this.languageRestartFailed("helper-start");
    }
}

Component.prototype.languageRestartFailed = function(reason)
{
    console.log("PJ_LANGUAGE_RESTART_FAILED:" + reason);
    var languageWidget = component.userInterface("LanguageWidget");
    var message = languageWidget && languageWidget.language && languageWidget.language.count >= 3
        ? qsTranslate("PlotJugglerInstaller", "Could not restart the installer. Close it and run it with --lang followed by one of: %1.")
            .replace("%1", "zh_CN, en_US, zh_TW")
        : qsTranslate("PlotJugglerInstaller", "Could not restart the installer. Close it and run it with --lang zh_CN or --lang en_US.");
    QMessageBox.warning("language.restart", qsTranslate("PlotJugglerInstaller", "Language selection"), message);
}

// IFW 4.10 xml:lang metadata uses the OS QLocale, independently of --lang.
// Use the same SDK-selected translation catalog as the wizard, including in
// maintenance mode. Only presentation values change, never component identity.
function retranslateComponentMetadata()
{
    component.setValue("DisplayName", qsTranslate("PlotJugglerInstaller", "PlotJuggler 4 zh-CN"));
    component.setValue("Description", qsTranslate("PlotJugglerInstaller", "Install PlotJuggler 4 zh-CN with its bundled Qt, FFmpeg and Python runtime."));
}

// IFW calls this reserved hook through QJSValue::call(), without binding the
// script instance as its receiver. Keep its work independent of `this`.
function retranslateTargetDirectory()
{
    retranslateComponentMetadata();
    if (targetDirectoryPage === null)
        return;
    targetDirectoryPage.windowTitle = qsTranslate("PlotJugglerInstaller", "Choose Installation Directory");
    targetDirectoryPage.description.setText(qsTranslate("PlotJugglerInstaller", "Please select where PlotJuggler 4 will be installed:"));
    updateTargetDirectory();
}

Component.prototype.retranslateUi = retranslateTargetDirectory;
