import re

class GrohePage:

    def __init__(self, page):

        self.page = page

        self.cookie_btn = page.locator(
            'xpath=//*[@id="onetrust-accept-btn-handler"]'
        )
        print(type(self.page))

        self.country_dropdown = page.locator(
            'xpath=//*[@id="Showroomlocator"]/div/div[1]/div/div[1]/div/div/div[2]/div/span/button'
        )

        self.city_dropdown = page.locator(
            'xpath=//*[@id="Showroomlocator"]/div/div[1]/div/div[2]/div/div/div/div/div/span/button'
        )

        self.search_box = page.locator('#__BVID__65')

        self.search_btn = page.locator(
            '//button[@class="btn-primary search_white input-geocode--search"]'
        )

        self.results = page.locator(".result-list--item")
        self.Direction=page.locator('.contact-card__footer>.contact-card__footerlink.icon_directions_solid')
        self.details=page.locator('.contact-card__footer>.contact-card__footerlink.icon_infocircle_solid')


    def open(self):

        self.page.goto(
            "https://www.grohe.co.in/en_in/our-service/showrooms-installer.html"
        )
    def click_on_details(self):
        self.details.click()
    def collect_lat_long(self):
        self.Direction.get_attribute('href')

    def accept_cookies(self):

        self.cookie_btn.click()


    def setup_filters(self):

        self.country_dropdown.click()
        self.city_dropdown.click()

    def search_city(self, city):

        self.search_box.click()
        self.search_box.press("Control+A")
        self.search_box.press("Backspace")
        self.search_box.fill(city)

        self.search_btn.click()
        
        

    def get_result_count(self):

        return self.results.count()

    def get_store_data(self, index):

        item = self.results.nth(index)
        direction = item.locator(".contact-card__footer>.contact-card__footerlink.icon_directions_solid")
        print("Index =", index)
        print("Direction count =", direction.count())

        maps_url = item.locator(
            ".contact-card__footer>.contact-card__footerlink.icon_directions_solid"
        ).get_attribute("href")

        lat = ""
        lng = ""

        match = re.search(
            r'/dir//([-0-9.]+),([-0-9.]+)/?',
            maps_url
        )

        if match:
            lat = match.group(1)
            lng = match.group(2)

        item.locator(
            ".contact-card__footer>.contact-card__footerlink.icon_infocircle_solid"
        ).click(timeout=10000)
        

        branch = ""
        address = ""
        contact = ""
        email = ""

        try:
            branch = self.page.locator(
                "//h3[@class='headline h3 mb-3']"
            ).inner_text()
        except:
            pass

        try:
            address = self.page.locator(
                "//dl[@class='contact-card__address container']//address"
            ).inner_text()
        except:
            pass

        try:
            contact = self.page.locator(
                "a.link.p-tel.icon_contact_phone_white.text-white:visible"
            ).inner_text()

            contact = "PH:" + contact

        except:
            pass

        try:
            email = self.page.locator(
                "a.link.p-name.u-email.icon_contact_mail_white.text-white:visible"
            ).inner_text()

        except:
            pass

        self.page.locator("span.icon_close_white").click()

        return {
            "branch": branch,
            "address": address,
            "contact": contact,
            "email": email,
            "lat": lat,
            "lng": lng
        }