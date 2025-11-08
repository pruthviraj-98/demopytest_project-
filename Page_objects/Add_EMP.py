from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By


class Add_EMP:

    Click_PIM_XPATH = (By.XPATH, "//span[@class='oxd-text oxd-text--span oxd-main-menu-item--name'][normalize-space("
                                 ")='PIM']")
    click_On_add_button=(By.XPATH,"//button[normalize-space()='Add']")
    Enter_FirstName_XPATH=(By.XPATH,"//input[@placeholder='First Name']")
    Enter_MiddleName_XPATH=(By.XPATH,"//input[@placeholder='Middle Name']")
    Enter_LastName_XPATH=(By.XPATH,"//input[@placeholder='Last Name']")
    click_On_save_Button_XPATH=(By.XPATH,"//button[@type='submit']")
    verify_Add_EMP_XPATH=(By.XPATH,"//h6[normalize-space()='Personal Details']")
    click_On_Add_EMP_XPATH = (By.XPATH,"//a[normalize-space()='Add Employee']")



    def __init__(self,driver):
        self.driver = driver


    def click_On_PIM(self):
        self.driver.find_element(*Add_EMP.Click_PIM_XPATH).click()

    def click_On_Add_Button(self):
        self.driver.find_element(*Add_EMP.click_On_add_button).click()

    def Enter_FirstName(self,FirstName):
        self.driver.find_element(*Add_EMP.Enter_FirstName_XPATH).send_keys(FirstName)

    def Enter_MiddleName(self,MiddleName):
        self.driver.find_element(*Add_EMP.Enter_MiddleName_XPATH).send_keys(MiddleName)

    def Enter_LastName(self,LastName):
        self.driver.find_element(*Add_EMP.Enter_LastName_XPATH).send_keys(LastName)


    def Click_On_Save_Button(self):
        self.driver.find_element(*Add_EMP.click_On_save_Button_XPATH).click()


    def click_On_addEMP(self):
        self.driver.find_element(*Add_EMP.click_On_Add_EMP_XPATH).click()



    def Verify_Add_EMP(self):
        try:
            self.driver.find_element(*Add_EMP.verify_Add_EMP_XPATH)
            return True
        except NoSuchElementException:
            return False

