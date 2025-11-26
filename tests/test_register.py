from playwright.sync_api import Page
import pytest
#import my generate_fake_user function
from tests.data.fake_data import generate_fake_user

def test_register_new_user(page: Page):
    fake_user = generate_fake_user()
    page.goto('http://host.docker.internal:3000')
    registerLocator = page.locator('#sign-up-link')
    registerLocator.click()
    #input newly created user data into the registration form
    page.locator('input[name="email"]').fill(fake_user['email'])
    page.locator('input[name="password1"]').fill(fake_user['password'])
    page.locator('input[name="password2"]').fill(fake_user['password'])
    #submit and validate correct response
    page.click('button[type="submit"]')
    # Verify registration success by checking for a welcome message or redirection
    page.screenshot(path="./tests/test_screenshots/register_new_user.png")
    verificationSent = page.locator('//html/body/div[3]/div[2]/div/p').text_content()
    assert verificationSent == "Verify Your E-mail Address"