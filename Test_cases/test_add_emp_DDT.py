import time
import unittest

from Page_objects.Add_EMP import Add_EMP
from Page_objects.Login import loginpage
from utilities import xlutils
from utilities.Logger import logenrator
from utilities.readproperties import readconfig


class Test_Add_EMP_DDT:
    Url = readconfig.geturl()
    Username = readconfig.getusername()
    Password = readconfig.getpassword()
    log = logenrator.loggen()
    FirstName = readconfig.FirstName()
    MiddleName= readconfig.MiddleName()
    LastName = readconfig.LastName()
    path = "C:\\demopytest_project\\Test_Data\\Add_Emp.xlsx"


    def test_add_EMP_DDT_005(self,setup):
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
        self.Row = xlutils.getrowcount(self.path,"Sheet1")
        print(self.Row)

        Status_list = []
        for r in range(2,self.Row+1):
            self.FirstName = xlutils.readata(self.path, "Sheet1", r, 2)
            self.MiddleName =  xlutils.readata(self.path,"Sheet1",r,3)
            self.LastName = xlutils.readata(self.path,"Sheet1",r,4)

            self.AE.Enter_FirstName(self.FirstName)
            self.log.info("Enter FirstName" + self.FirstName)
            self.AE.Enter_MiddleName(self.MiddleName)
            self.log.info("Enter Middle Name" + self.MiddleName)
            self.AE.Enter_LastName(self.LastName)
            self.log.info("Enter Last Name" + self.LastName)
            self.AE.Click_On_Save_Button()
            self.log.info("Click On Save Button")



            if self.AE.Verify_Add_EMP() == True:
                self.AE.click_On_addEMP()
                Status_list.append("Pass")
                xlutils.wirtedata(self.path,"Sheet1",r,5,"Pass")
                print("Test case004 is passed ")
                self.log.info("Test case 004 is paased")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")

            else:
                Status_list.append("Fail")
                xlutils.wirtedata(self.path,"Sheet1",r,5,"Fail")
                print("Test case004 is Failed")
                self.log.info("Test case 004 is Failed")
                self.driver.save_screenshot("C:\\demopytest_project\\Screenshot.png")

        print(Status_list)
        self.log.info("click on menu button")
        self.lp.click_On_Menu_Button()
        self.log.info("click on logout button")
        self.lp.click_On_Logout()
        if "Fail" not in Status_list:
            print("Test case is passed")
            assert True
        else:
            print("Test case is Faild")
            assert False













