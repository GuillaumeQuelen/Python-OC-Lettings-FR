"""Functional test: a visitor browses the site in a real browser."""
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from lettings.models import Address, Letting


@pytest.fixture
def browser():
    """Start Chrome without a window and close it after the test."""
    options = webdriver.ChromeOptions()
    options.add_argument('--headless=new')
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def wait_for_title(browser, text):
    """Wait until the main title of the page contains the text."""
    WebDriverWait(browser, 10).until(
        EC.text_to_be_present_in_element((By.TAG_NAME, 'h1'), text)
    )


def test_visitor_opens_a_letting(browser, live_server):
    """A visitor goes from the home page to the details of a letting."""
    address = Address.objects.create(
        number=7217, street='Bedford Street', city='Brunswick',
        state='GA', zip_code=31525, country_iso_code='USA',
    )
    Letting.objects.create(title='Joshua Tree Green Haus', address=address)

    browser.get(live_server.url)
    browser.find_element(By.CSS_SELECTOR, 'a[href="/lettings/"]').click()
    wait_for_title(browser, 'Lettings')
    browser.find_element(By.LINK_TEXT, 'Joshua Tree Green Haus').click()
    wait_for_title(browser, 'Joshua Tree Green Haus')
    assert 'Bedford Street' in browser.page_source
