import time
from logging import CRITICAL
from tkinter.constants import NORMAL

from allure_commons.types import AttachmentType
import allure
import pytest
from Page_objects.Login import loginpage
from utilities.readproperties import readconfig
from utilities.Logger import logenrator




class Test_login:
    Url = readconfig.geturl()
    Username  = readconfig.getusername()
    Password = readconfig.getpassword()
    log = logenrator.loggen()


    @allure.description("This test case verfy page_Title")
    @allure.severity(severity_level=CRITICAL)
    def test_page_title001(self,setup):
        self.log.info("Test case 001 is start")
        self.driver = setup
        self.log.info("going to url")
        self.driver.get(self.Url)
        self.log.info("verify page title")
        if self.driver.title == "OrangeHRM":
            assert True
            self.log.info("Test case001 is passed")
            print("Test case 001 is passed")

        else:
            self.log.info("Test case001 is Failed")
            print("Test case 001 is Failed")
            assert False


    @allure.description("This test case is verifying login functionlity")
    @allure.severity(severity_level=NORMAL)
    @allure.link("https://opensource-demo.orangehrmlive.com//web/index.php//auth//login")
    def test_login002(self,setup):
        self.log.info("Test case 002 is  start")
        self.driver = setup
        self.log.info("going to url"+self.Url)
        self.driver.get(self.Url)
        self.lp = loginpage(self.driver)
        self.log.info("Entering Username-->"+self.Username)
        self.lp.Enter_UserName(self.Username)
        self.log.info("Entering password"+self.Password)
        self.lp.Enter_Password(self.Password)
        self.log.info("click on login")
        self.lp.click_On_Login()
        # self.lp.Enter_UserName("Admin")
        # self.lp.Enter_Password("admin123")
        self.log.info("verifing login status")
        if self.lp.verify_login_status()  == True:
            self.log.info("click on menu button")
            self.lp.click_On_Menu_Button()
            self.log.info("click on logout button")
            self.lp.click_On_Logout()
            self.log.info("save test case 001 pass screen shot ")
            self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
            allure.attach(self.driver.get_screenshot_as_png(), name="screenshoot",AttachmentType=AttachmentType.PNG)
            self.log.info("Test case002 is passed")
            print("Test case002 is Passed")
            assert True
        else:
            self.log.info("save screenshot test case002 is Failed")
            allure.attach(self.driver.get_screenshot_as_png(),name="screenshot",AttachmentType=AttachmentType.PNG)
            self.log.info("Test case002 is Failed")
            print("Test Case002 is Failed")
            assert False

