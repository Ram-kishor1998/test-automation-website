import json
from playwright.async_api import Page, expect

from Pages.Form_page import FormPage

URL = ("https://testautomationpractice.blogspot.com/")

with open("test_data/form_data.json", "r") as file:
    test_data = json.load(file)


async def test_fill_form(page:Page):
    await page.goto(URL)

    form = FormPage(page)

    data = test_data["valid_user"]

    await form.enter_name(data["name"])
    await form.enter_email(data["email"])
    await form.enter_phone(data["phone"])
    await form.enter_address(data["address"])

    await page.wait_for_timeout(3000)

    await expect(form.name).to_have_value(data["name"])

    await expect(form.email).to_have_value(data["email"])

    await expect(form.phone).to_have_value(data["phone"])

    await expect(form.address).to_have_value(data["address"])
