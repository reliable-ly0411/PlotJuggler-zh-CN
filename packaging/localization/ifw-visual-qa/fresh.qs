function Controller() { console.log("PJ_QA: fresh controller loaded"); }
Controller.prototype.IntroductionPageCallback = function() {
    gui.clickButton(buttons.NextButton, 250);
};
Controller.prototype.DynamicLanguageWidgetCallback = function() {
    gui.clickButton(buttons.NextButton, 250);
};
Controller.prototype.DynamicTargetWidgetCallback = function() {
    var page = gui.pageWidgetByObjectName("DynamicTargetWidget");
    var label = page && gui.findChild(page, "warning");
    var field = page && gui.findChild(page, "targetDirectory");
    var actual = field ? String(field.text).replace(/\\/g, "/").toLowerCase() : "";
    var warning = label ? String(label.text) : "";
    if (String(installer.value("UILanguage")) !== "zh_CN" ||
            actual !== String(installer.value("QAExpectedTarget")).toLowerCase() ||
            warning.indexOf("\u6b63\u5728\u5b89\u88c5\u5230\u5df2\u6709\u76ee\u5f55") < 0 ||
            warning.indexOf("\u5378\u8f7d\u65f6\u5c06\u6e05\u9664") < 0)
        throw Error("Unexpected target or translated warning");
    console.log("PJ_QA_READY:fresh:zh_CN");
    // Leave the real page displayed; never advance to installation.
};
