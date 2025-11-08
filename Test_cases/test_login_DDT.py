import time

import allure
from allure_commons.types import AttachmentType

from Page_objects.Login import loginpage
from utilities import xlutils
from utilities.readproperties import readconfig
from utilities.Logger import logenrator




class Test_login:
    Url = readconfig.geturl()
    Username  = readconfig.getusername()
    Password = readconfig.getpassword()
    log = logenrator.loggen()
    path = "C:\\demopytest_project\\Test_Data\\Login.xlsx"


    def test_login002(self,setup):
        self.log.info("Test case 002 is  start")
        self.driver = setup
        self.log.info("going to url"+self.Url)
        self.driver.get(self.Url)
        self.lp = loginpage(self.driver)
        self.Row = xlutils.getrowcount(self.path,"Sheet1")
        print(self.Row)

        login_status=[]
        for r in range(2,self.Row+1):
            self.username = xlutils.readata(self.path,"Sheet1",r,1)
            self.password = xlutils.readata(self.path,"Sheet1",r,2)
            self.log.info("Entering Username-->" + self.Username)
            self.lp.Enter_UserName(self.Username)
            self.log.info("Entering password" + self.Password)
            self.lp.Enter_Password(self.Password)
            self.log.info("click on login")
            self.lp.click_On_Login()

            if self.lp.verify_login_status() == True:
                self.log.info("click on menu button")
                self.lp.click_On_Menu_Button()
                self.log.info("click on logout button")
                self.lp.click_On_Logout()
                self.log.info("save test case 001 pass screen shot ")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
                # allure.attach(self.driver.save_screenshot(),name="Screenshot",AttachmentType=AttachmentType.png)
                self.log.info("Test case002 is passed")
                login_status.append("Pass")
                xlutils.wirtedata(self.path,"Sheet1",r,4,"Pass")
                xlutils.wirtedata(self.path,"Sheet1",r,5,"Pass")
                print("Test case002 is Passed")

            else:
                login_status.append("Fail")
                xlutils.wirtedata(self.path,"Sheet1",r,4,"Fail")
                xlutils.wirtedata(self.path,"Sheet1",r,5,"Pass")
                self.log.info("save screenshot test case002 is Failed")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
                # allure.attach(self.driver.save_screenshot(),name="Screenshot",AttachmentType=AttachmentType.png)
                self.log.info("Test case002 is Failed")
                print("Test Case002 is Failed")


        print(login_status)
        if "Fail" not in login_status:
            print("Test cas is passed")
            # assert True

        else:
            print("Test case is Failed")
            # assert False




        # if self.lp.verify_login_status()  == True:
        #     self.log.info("click on menu button")
        #     self.lp.click_On_Menu_Button()
        #     self.log.info("click on logout button")
        #     self.lp.click_On_Logout()
        #     self.log.info("save test case 001 pass screen shot ")
        #     self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
        #     self.log.info("Test case002 is passed")
        #     print("Test case002 is Passed")
        #     assert True
        # else:
        #     self.log.info("save screenshot test case002 is Failed")
        #     self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")
        #     self.log.info("Test case002 is Failed")
        #     print("Test Case002 is Failed")
        #     assert False

