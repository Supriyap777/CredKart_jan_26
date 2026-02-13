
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
from Utilities.XLUtils import Excel_methods


@pytest.mark.usefixtures("browser_setup")
class Test_User_Profile:
    driver = None
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    login_url = ReadConfigClass.get_data_for_login_url()
    registration_url = ReadConfigClass.get_data_for_registration_url()
    log = log_generator_class.log_gen_method()
    excel_path = ".\\Test_Data\\Credkart_Test_Data.xlsx"
    sheet_name = "Sheet1"

    @pytest.mark.smoke
    @pytest.mark.flaky(rerun = 1,rerun_delay = 1)
    def test_CredKart_login_Excel_ddt_002(self): #ddt means data driven testcases

        self.log.info("Testcase test_CredKart_login_002 is started")

        self.driver.get(self.login_url)
        self.log.info(f"Opening Browser and getting {self.login_url}")



        self.lp = Login_Page_Class(self.driver) #Here we created login page class object and now we  can access the methods
        self.log.info("Reading data from excel")
        self.rows = Excel_methods.get_count_rows(self.excel_path, self.sheet_name)
        self.log.info(f"Number of rows in excel is {self.rows}")

        result_list = []
        for i in range(2,self.rows +1):
            self.email = Excel_methods.read_data_from_excel(self.excel_path, self.sheet_name,i,2)
            self.password = Excel_methods.read_data_from_excel(self.excel_path, self.sheet_name,i,3)
            self.expected_result =Excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,4)



            #Enter_Username
            self.log.info(f"Entering the Email {self.email}")
            self.lp.Enter_Email(self.email)

            #Enter_Password
            self.log.info(f"Entering the Password")
            self.lp.Enter_Password(self.password)

            #Click on Login Button
            self.log.info(f"Clicking on Login Button")
            self.lp.Click_Login_Register_Btn()


            self.log.info(f"Checking the Login Status")
            if self.lp.Verify_menu_button_visibility() == "Pass":
                self.log.info("User Login Successfully and taking screenshot")
                self.driver.save_screenshot(f".\\Screenshots\\User login Successful_{self.email}.png")
                self.log.info(f"Clicking on Menu button")
                self.lp.Click_Menu_Btn()
                self.log.info(f"Clicking on Logout button")
                self.lp.Click_Logout_Btn()
                actual_result = "login_pass"
            else:
                self.log.info("User Login Successfully and taking screenshot")
                self.driver.save_screenshot(f".\\Screenshots\\User login Failed_{self.email}.png")
                actual_result = "login_fail"


            if actual_result == self.expected_result:
                result_list.append("Pass")
                test_case_status = "Pass"
            else:
                result_list.append("Fail")
                test_case_status = "Fail"

            Excel_methods.write_data_from_excel(self.excel_path, self.sheet_name, i, 5, actual_result)
            Excel_methods.write_data_from_excel(self.excel_path, self.sheet_name, i, 6, test_case_status)
            self.driver.get(self.login_url)

            print(f"result_list--> {result_list}")
            if "Fail" not in result_list:
                print("Test Case Passed")
            else:
                print("Test Case Failed")
                assert False
            self.log.info("Testcase test_CredKart_login_002 is Completed")

# pytest -v -s -n=auto --html=Html_Reports/my_report.html

#pytest -n=auto --alluredir="Allure_Reports"

