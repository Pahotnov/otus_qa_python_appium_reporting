from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.remote.command import Command

options = AppiumOptions()
options.load_capabilities({
    "platformName": "Android",
    "appium:automationName": "uiautomator2"
})
class ReportCommand(Command):
    GET_REPORT: str = "getReport"
    DELETE_REPORT: str = "deleteReport"
    SET_TEST_INFO: str = "setTestInfo"

appium_server_url = 'http://192.168.1.134:4723'

def test_swipe(driver, report):
    try:
        while True:
            elements = driver.find_elements(AppiumBy.ID, "com.csdroid.pkg:id/recycler")
            print(elements[0].rect)

            driver.swipe(elements[1].rect['x'], elements[1].rect['y'], elements[0].rect['x'], elements[0].rect['y'])

            elements = driver.find_elements(AppiumBy.ID, "com.csdroid.pkg:id/tv_title")
            element_names = [name.text for name in elements]
            print(element_names)

            if 'Calendar' in element_names:
                driver.find_element(by=AppiumBy.XPATH, value='//android.widget.TextView'
                                                             '[@resource-id="com.csdroid.pkg:id/tv_title" '
                                                             'and @text="Calendar"]').click()
                break
    finally:

        test_status = "PASSED" if 'Calendar' in element_names else "FAILED"

        driver.execute(ReportCommand.SET_TEST_INFO,
                   {"sessionId": driver.session_id, "testName": 'test', "testStatus": test_status})
        html = driver.execute(ReportCommand.GET_REPORT)
        with open("report.html", "wt") as r:
            r.write(html['value'])
