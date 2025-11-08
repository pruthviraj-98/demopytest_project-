
from Page_objects.Login import loginpage
from Test_cases.conftest import getreadataforlogin
from utilities.readproperties import readconfig
from utilities.Logger import logenrator




class Test_login_params:
    Url = readconfig.geturl()
    Username  = readconfig.getusername()
    Password = readconfig.getpassword()
    log = logenrator.loggen()



    def test_login_params003(self, setup, getreadataforlogin):
        self.log.info("Test case 002 is  start")
        self.driver = setup
        self.log.info("going to url"+self.Url)
        self.driver.get(self.Url)
        self.lp = loginpage(self.driver)
        self.lp.Enter_UserName(getreadataforlogin[0])
        self.log.info("Entering Username-->"+self.Username)
        self.lp.Enter_Password(getreadataforlogin[1])
        self.log.info("Entering password"+self.Password)
        self.log.info("click on login")
        self.lp.click_On_Login()
        self.log.info("verifing login status")
        if self.lp.verify_login_status()  == True:
            if getreadataforlogin[2] == "Pass":
                self.log.info("click on menu button")
                self.lp.click_On_Menu_Button()
                self.log.info("click on logout button")
                self.lp.click_On_Logout()
                self.log.info("save test case 001 pass screen shot ")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
                self.log.info("Test case003 is passed")
                print("Test case003 is Passed")
                assert True
            else:
                print("Test case003 is Failed")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
                self.log.info("Test case003 is Failed")
                assert False

        else:
            if getreadataforlogin[2]=="Fail":
                print("Test case003 is Passed")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
                self.log.info("Test case003 is Passed")
                assert True

            else:
                print("Test case003 is Failed")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
                self.log.info("Test case003 is Failed")
                assert False