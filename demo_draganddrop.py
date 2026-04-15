# import pytest
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains
# import time
#
#
# @pytest.fixture
# def driver():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()
#
#
# def switch_to_frame(driver):
#     # Switch to iframe where drag-drop exists
#     iframe = driver.find_element(By.CSS_SELECTOR, ".demo-frame")
#     driver.switch_to.frame(iframe)
#
#
# def test_drag_and_drop_positive(driver):
#     driver.get("https://jqueryui.com/droppable/")
#     time.sleep(2)
#
#     switch_to_frame(driver)
#
#     source = driver.find_element(By.ID, "draggable")
#     target = driver.find_element(By.ID, "droppable")
#
#     actions = ActionChains(driver)
#     actions.drag_and_drop(source, target).perform()
#
#     time.sleep(2)
#
#     # Validate success
#     assert "Dropped!" in target.text


#
#
# def test_drag_and_drop_negative(driver):
#     driver.get("https://jqueryui.com/droppable/")
#     time.sleep(2)
#
#     switch_to_frame(driver)
#
#     source = driver.find_element(By.ID, "draggable")
#     target = driver.find_element(By.ID, "droppable")
#
#     # DO NOT perform drag and drop
#
#     time.sleep(2)
#
#     # Validate failure condition
#     assert "Dropped!" not in target.text


import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def switch_to_frame(driver):
    WebDriverWait(driver, 10).until(
        EC.frame_to_be_available_and_switch_to_it((By.CLASS_NAME, "demo-frame"))
    )

# drag and drop positive test case
def test_drag_and_drop_positive(driver):
    driver.get("https://jqueryui.com/droppable/")

    switch_to_frame(driver)

    source = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "draggable"))
    )
    target = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "droppable"))
    )

    actions = ActionChains(driver)

    # More reliable drag and drop
    actions.click_and_hold(source).move_to_element(target).release().perform()

    # Validate drop happened
    assert target.text == "Dropped!"

# Drag and drop Negative test case
def test_drag_and_drop_negative(driver):
    driver.get("https://jqueryui.com/droppable/")

    switch_to_frame(driver)

    target = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "droppable"))
    )

    # Validate without dragging
    assert target.text == "Drop here"