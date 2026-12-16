from playwright.async_api import Page

class FormPage:
    def  __init__(self, page:Page):
        self.page = page

        self.name = page.locator("#name")
        self.email = page.locator("#email")
        self.phone = page.locator("#phone")
        self.address = page.locator("#textarea")

    async def enter_name(self, name):
        await self.name.fill(name)

    async def enter_email(self, email):
        await self.email.fill(email)

    async def enter_phone(self, phone):
        await self.phone.fill(phone)

    async def enter_address(self, address):
        await self.address.fill(address)    
