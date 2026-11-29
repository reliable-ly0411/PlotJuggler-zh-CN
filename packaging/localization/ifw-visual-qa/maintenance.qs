function Controller() {}
Controller.prototype.IntroductionPageCallback = function() {
    var page = gui.currentPageWidget();
    var radio = gui.findChild(page, "PackageManagerRadioButton");
    if (!radio || radio.enabled)
        throw Error("Expected a disabled package manager in the default offline installer");
    console.log("PJ_QA_READY:maintenance:offline");
    // Do not change repositories or components.
};
