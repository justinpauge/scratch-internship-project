from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from app.application import Application


def browser_init(context):
    context.driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )
    context.driver.maximize_window()
    context.driver.implicitly_wait(4)
    context.driver.wait = WebDriverWait(context.driver, 10)
    context.app = Application(context.driver)


def before_scenario(context, scenario):
    print('\nStarted scenario:', scenario.name)
    browser_init(context)


def before_step(context, step):
    print('\nStarted step:', step.name)


def after_step(context, step):
    if step.status == 'failed':
        print('\nStep failed:', step.name)
        context.driver.save_screenshot(f"failed_{step.name}.png")
        print("Step failed. Pausing browser for inspection...")
        input("Press Enter to close browser...")

def after_scenario(context, scenario):
##    context.driver.quit()
    pass
