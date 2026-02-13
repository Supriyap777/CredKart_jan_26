"""
TestCases
1.Login
2.Registration
3.Checkout
4.Amount Verification
5.Logic with params
6.logic with Excel
7.Registration with params
8.Registration with Excel

mostly all youre sanity and smoke testcases are in automation list.
"""
import allure
import pytest
from faker.proxy import Faker
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.expected_conditions import element_located_selection_state_to_be
from selenium.webdriver.support.wait import WebDriverWait

from PageObjects.Login_Page import Login_Page_Class
from PageObjects.Registration_Page import Registration_Page_Class
from Utilities.Logger import log_generator_class
from Utilities.ReadConfig import ReadConfigClass


@pytest.mark.usefixtures("browser_setup")
class Test_User_Profile:
    driver = None
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    login_url = ReadConfigClass.get_data_for_login_url()
    registration_url = ReadConfigClass.get_data_for_registration_url()
    log = log_generator_class.log_gen_method()

    @allure.title("TEST_VERIFY_CREDKART")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.epic("Epic:Userprofile")
    @allure.description("This is testcase to validate credkart website title")
    @allure.label(login_url)
    @allure.issue("title verification")
    @allure.story("credkart:userlogin")
    @pytest.mark.smoke
    @pytest.mark.flaky(rerun=1, rerun_delay=1)
    def test_verify_Credkart_url_001(self):
        # self.log.debug('This is debug info')
        # self.log.info('This is info log')
        # self.log.warning('This is warning log')
        # self.log.error('This is error log')
        # self.log.critical('This is critical log')
        self.log.info("Testcase test_verify_url_001 is started")
        self.driver.get(self.login_url)
        self.log.info(f"Opening Browser and getting {self.login_url}")
        self.log.info(f"Checking Driver Title")

        if self.driver.title == "CredKart":
            print(f"driver.title -->{self.driver.title}")
            self.log.info("Testcase test_verify_url_001 is Passed")
            self.log.info(f"Taking Screenshot")
            self.driver.save_screenshot(".\\Screenshots\\test_verify_Credkart_url_001_pass.png")
            allure.attach.file(".\\Screenshots\\test_verify_Credkart_url_001_pass.png",attachment_type=allure.attachment_type.PNG)
        else:
            self.log.info("Testcase test_verify_url_001 is Failed")
            self.log.info(f"Taking Screenshot")
            self.driver.save_screenshot(".\\Screenshots\\test_verify_Credkart_url_001_fail.png")
            assert False
        self.log.info("Testcase test_verify_url_001 is Completed")

    @allure.title("TEST_LOGIN_CREDKART")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.epic("Epic:Userprofile:user login")
    @allure.description("This is testcase to validate credkart website user login")
    @allure.label(login_url)
    @allure.issue("user login")
    @allure.story("credkart:user login")
    @pytest.mark.smoke
    @pytest.mark.flaky(rerun=1, rerun_delay=1)

    def test_CredKart_login_002(self):
        self.log.info("Testcase test_CredKart_login_002 is started")

        #driver = webdriver.Chrome()
        self.driver.get(self.login_url)
        self.log.info(f"Opening Browser and getting {self.login_url}")

        # email_id = "Credencetest@test.com"
        # pass_word = "Credence@123"

        self.lp = Login_Page_Class(self.driver) #Here we created login page class object and now we  can access the methods

        #Enter_Username
        # email = self.driver.find_element(By.XPATH,"//input[@id='email']")
        # email.send_keys(email_id)
        self.log.info(f"Entering the Email {self.email}")
        self.lp.Enter_Email(self.email)

        #Enter_Password
        # password = self.driver.find_element(By.XPATH,"//input[@id='password']")
        # password.send_keys(pass_word)
        self.log.info(f"Entering the Password")
        self.lp.Enter_Password(self.password)

        #Click on Login Button
        # login_button = self.driver.find_element(By.XPATH,"//button[@type='submit']")
        # login_button.click()
        self.log.info(f"Clicking on Login Button")
        self.lp.Click_Login_Register_Btn()

        # wait = WebDriverWait(self.driver, 5)
        # try:
        #     wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"/html/body/div/div[1]/p[1]")))
        #     element = self.driver.find_element(By.XPATH,"/html/body/div/div[1]/p[1]")
        #     print("User Login Successful")
        #     menu = self.driver.find_element(By.XPATH,"//a[@role='button']")
        #     menu.click()
        #     logout = self.driver.find_element(By.XPATH,"//a[normalize-space()='Logout']")
        #     logout.click()
        #
        # except:
        #     print("User Login Failed")
        #     assert False,"User Login Failed"



        self.log.info(f"Checking the Login Status")
        if self.lp.Verify_menu_button_visibility() == "Pass":
            self.log.info("User Login Successfully and taking screenshot")
            self.driver.save_screenshot(f".\\Screenshots\\User login Successful_{self.email}.png")
            allure.attach.file(f".\\Screenshots\\User login Successful_{self.email}.png",attachment_type=allure.attachment_type.PNG)
            self.log.info(f"Clicking on Menu button")
            self.lp.Click_Menu_Btn()
            self.log.info(f"Clicking on Logout button")
            self.lp.Click_Logout_Btn()
        else:
            self.log.info("User Login Successfully and taking screenshot")
            self.driver.save_screenshot(f".\\Screenshots\\User login Failed_{self.email}.png")
            allure.attach.file(f".\\Screenshots\\User login Failed_{self.email}.png",attachment_type=allure.attachment_type.PNG)
            assert False, "User Login Failed"
        self.log.info("Testcase test_CredKart_login_002 is Completed")

    @allure.title("TEST_Registration_CREDKART")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.epic("Epic:Userprofile:user registration")
    @allure.description("This is testcase to validate credkart website user registration")
    @allure.label(login_url)
    @allure.issue("user registration")
    @allure.story("credkart:user registration")
    @pytest.mark.smoke
    @pytest.mark.flaky(rerun=1, rerun_delay=1)
    def test_CredKart_registration_003(self):
        self.log.info("Testcase test_CredKart_registration_003 is started")
        self.driver.get(self.registration_url)
        self.log.info(f"Opening Browser and getting {self.registration_url}")
        fake_username = Faker().user_name()
        fake_email = Faker().email()
        self.log.info(f"Generating fake data for username -->{fake_username} and fake email -->{fake_email}")
        pass_data = "Credence_user_101@123"


        self.rp = Registration_Page_Class(self.driver)
        # Enter Username
        # username_value = f"Credence_user_{value}"
        # username = driver.find_element(By.XPATH, "//input[@id='name']")
        # username.send_keys(username_value)
        self.log.info(f"Entering the Username {fake_username}")
        self.rp.Enter_Name(fake_username)

        # Enter Email
        # email = driver.find_element(By.XPATH, "//input[@id='email']")
        # email.send_keys(f"Credence_user_{value}@gmail.com")
        self.log.info(f"Entering the Email {fake_email}")
        self.rp.Enter_Email(fake_email)

        # Enter Password
        # password = driver.find_element(By.XPATH, "//input[@id='password']")
        # password.send_keys("Credence_user_101@123")
        self.log.info(f"Entering the Password")
        self.rp.Enter_Password(pass_data)


        # Enter  Confirm Password
        # confirm_password = driver.find_element(By.XPATH, "//input[@id='password-confirm']")
        # confirm_password.send_keys("Credence_user_101@123")
        self.log.info(f"Entering the Confirm Password")
        self.rp.Enter_Confirm_Password(pass_data)

        # time.sleep(2)
        # # Click on register button
        # register_button = driver.find_element(By.XPATH, "//button[@type='submit']")
        # register_button.click()
        self.log.info(f"Clicking on Register Button")
        self.rp.Click_Login_Register_Btn()

        self.log.info(f"Checking the Registration Status")
        if self.rp.Verify_menu_button_visibility() == "Pass":
            self.log.info("User Registered Successfully and taking screenshot")
            self.driver.save_screenshot(f".\\Screenshots\\User Registration Successful_{fake_username}.png")
            allure.attach.file(f".\\Screenshots\\User Registration Successful_{fake_username}.png",attachment_type=allure.attachment_type.PNG)
            self.log.info(f"Clicking on Menu button")
            self.rp.Click_Menu_Btn()
            self.log.info(f"Clicking on Logout button")
            self.rp.Click_Logout_Btn()
        else:
            self.log.info("User Registered Successfully and taking screenshot")
            self.driver.save_screenshot(f".\\Screenshots\\User Registration Failed_{fake_username}.png")
            allure.attach.file(f".\\Screenshots\\User Registration Failed_{fake_username}.png",attachment_type=allure.attachment_type.PNG)
            assert False, "User Login Failed"
        self.log.info("Testcase test_CredKart_registration_003 is Completed")



# pytest -v -s -n=auto --html=Html_Reports/my_report.html