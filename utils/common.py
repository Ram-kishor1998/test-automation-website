import os 
from playwright.async_api import async_playwright, Page ,expect


class common :

    def __init__(self, page:Page):
        self.page = page

    async def open_url(self, url:str):
        await self.page.goto("https://testautomationpractice.blogspot.com/2018/09/automation-form.html")

    # async def get_title(self):
    #     return await self.page.title()

    # async def refresh_page(self):
    #     await self.page.reload()

    # async def go_back(self):
    #     await self.page.go_back()

    # async def go_forward(self):
    #     await self.page.go_forward()    

