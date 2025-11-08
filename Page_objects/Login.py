from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By


class loginpage:
    Enter_Username_XPATH = (By.XPATH,"//input[@placeholder='Username']")
    Enter_Password_XPATH = (By.XPATH,"//input[@placeholder='Password']")
    Click_On_Login_XPATH = (By.XPATH,"//button[@type='submit']")
    click_on_menu_Button_XPATH=(By.XPATH,"//p[@class='oxd-userdropdown-name']")
    click_On_Logout_Button_XPATH=(By.XPATH,"//a[normalize-space()='Logout']")



    def __init__(self,driver):
        self.driver = driver

    def Enter_UserName(self,UserName):
        self.driver.find_element(*loginpage.Enter_Username_XPATH).send_keys(UserName)

    def Enter_Password(self,Password):
        self.driver.find_element(*loginpage.Enter_Password_XPATH).send_keys(Password)

    def click_On_Login(self):
        self.driver.find_element(*loginpage.Click_On_Login_XPATH).click()

    def click_On_Menu_Button(self):
        self.driver.find_element(*loginpage.click_on_menu_Button_XPATH).click()

    def click_On_Logout(self):
        self.driver.find_element(*loginpage.click_On_Logout_Button_XPATH).click()


    def verify_login_status(self):
        self.driver.implicitly_wait(10)
        try:
            self.driver.find_element(*loginpage.click_on_menu_Button_XPATH)
            return True

        except NoSuchElementException:
            return False



