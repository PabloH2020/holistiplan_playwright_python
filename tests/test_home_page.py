from playwright.sync_api import Page
import pytest
import random


#This scenario reviews if the element has the correct attributes. If the result passes, then it means that the Vue component is the cause of the NaN error.
def test_home_page_Nan_rewards_error(page: Page): 
    page.goto('http://host.docker.internal:3000')
    #data from vue component
    data_points = page.locator('//html/body/div[3]/div[2]/div[1]/div/div[2]/div').get_attribute('data-points')
    data_reward_id = page.locator('//html/body/div[3]/div[2]/div[1]/div/div[2]/div').get_attribute('data-reward-id')
    print("Data points:", data_points)
    print("Data reward ID:", data_reward_id)
    assert data_points != "NaN"
    assert data_reward_id != "NaN"


# This scenario validated the height of the reward boxes on the home page and takes a screenshot.
def test_home_page_reward_box_height(page: Page):
    page.goto('http://host.docker.internal:3000')
    reward_boxes = page.locator('.card.text-white.bg-primary')
    print("Number of reward boxes found:", reward_boxes.count())
    count = reward_boxes.count()
    heightValues = []
    for i in range(count):
        box = reward_boxes.nth(i)
        #validate the size of the box
        box_height = box.bounding_box()['height']
        heightValues.append(box_height)
    print("Reward box heights:", heightValues)
    all_equal = all(value == heightValues[0] for value in heightValues)
    assert all_equal
    page.screenshot(path="./tests/test_screenshots/home_page_reward_boxes.png")

#This scenario tests for a Page Error caused due to TypeError in the Bonus History API. This one will set to be run only on chromium browser.
@pytest.mark.only_browser("chromium")
def test_home_page_TypeError_Bonus_History_API(page: Page):
    page_errors = []
    page.on("pageerror", lambda error: page_errors.append(error))
    page.goto('http://host.docker.internal:3000')
    plus5 = page.get_by_text("+5")
    plus15 = page.get_by_text("+15")
    assert plus5 is not None
    assert plus15 is not None
    random_number = random.randint(5, 15)
    for i in range(random_number):
        plus5.click()
        plus15.click()
    assert not page_errors