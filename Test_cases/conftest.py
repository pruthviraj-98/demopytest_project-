import pytest
from selenium import webdriver


#
# def pytest_adoption(parser):
#     parser.addotion("--driver")
#
#
# @pytest.fixture()
# def browser(request):
#     return request.config.getoption("--driver")
#
#
# @pytest.fixture()
# def setup(driver):
#     if driver == "Chrome":
#         driver = webdriver.Chrome()
#         print("Launcing Chrome Browser")
#
#     elif  driver == "Firefox":
#         driver = webdriver.Firefox()
#         print("Launching Firfox Browser")
#
#     elif driver == "Edge":
#         driver = webdriver.Edge()
#         print("Launching Edge Browser")
#
#     else:
#         chrome_options = webdriver.ChromeOptions()
#         chrome_options.add_argument("headless")
#         driver = webdriver.Chrome(options=chrome_options)
#     driver.implicitly_wait(10)
#     driver.maximize_window()
#     return driver


def pytest_metadata(metadata):
    # To Add
    metadata["Environment"] = "Test"
    metadata['Project Name'] = 'OrangHRM'
    metadata['Module Name'] = 'Employee'
    metadata['Tester'] = 'pruthviraj'
    # Remove
    metadata.pop("Packages", None)
    metadata.pop("Plugins", None)






@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    # driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    return driver


@pytest.fixture(params=[
    ("Admin", "admin123", "Pass"),
    ("Admin1", "admin123", "Fail"),
    ("Admin", "admin1231", "Fail"),
    ("Admin1", "admin1231", "Fail")
])
def getreadataforlogin(request):
    return request.param


@pytest.fixture(params=[
    ("Pruthviraj","Ramesh","Deokate"),
    ("Ajinkya","Ravindra","Deokate"),
    ("Anand","Ravindra","Deokate"),
    ("Akash","Narayan","Marked")
])

def getreadataforaddEMP(request):
    return request.param