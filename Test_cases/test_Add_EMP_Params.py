

from Page_objects.Add_EMP import Add_EMP
from Page_objects.Login import loginpage
from utilities.Logger import logenrator
from utilities.readproperties import readconfig
from Test_cases.conftest import getreadataforaddEMP


class Test_Add_EMP:
    Url = readconfig.geturl()
    Username = readconfig.getusername()
    Password = readconfig.getpassword()
    log = logenrator.loggen()
    FirstName = readconfig.FirstName()
    MiddleName= readconfig.MiddleName()
    LastName = readconfig.LastName()


    def test_add_EMP004(self,setup,getreadataforaddEMP):
        self.log.info("Test case 002 is  start")
        self.driver = setup
        self.log.info("going to url" + self.Url)
        self.driver.get(self.Url)
        self.lp = loginpage(self.driver)
        self.log.info("Entering Username-->" + self.Username)
        self.lp.Enter_UserName(self.Username)
        self.log.info("Entering password" + self.Password)
        self.lp.Enter_Password(self.Password)
        self.log.info("click on login")
        self.lp.click_On_Login()
        self.AE = Add_EMP(self.driver)
        self.AE.click_On_PIM()
        self.log.info("click on PIM Button")
        self.AE.click_On_Add_Button()
        self.log.info("click on add Button")
        self.AE.Enter_FirstName(getreadataforaddEMP[0])
        self.log.info("Enter FirstName"+self.FirstName)
        self.AE.Enter_MiddleName(getreadataforaddEMP[1])
        self.log.info("Enter Middle Name"+self.MiddleName)
        self.AE.Enter_LastName(getreadataforaddEMP[2])
        self.log.info("Enter Last Name"+self.LastName)
        self.AE.Click_On_Save_Button()
        self.log.info("Click On Save Button")


        if self.AE.Verify_Add_EMP()== True:
            self.log.info("click on menu button")
            self.lp.click_On_Menu_Button()
            self.log.info("click on logout button")
            self.lp.click_On_Logout()
            print("Test case004 is passed ")
            self.log.info("Test case 004 is paased")
            self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
            assert True
        else:
            print("Test case004 is Failed")
            self.log.info("Test case 004 is Failed")
            self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
            assert False



