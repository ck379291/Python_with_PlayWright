import csv
import os
from playwright.sync_api import expect
os.chdir(r'D:\\chaitanya!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!@@@@\\Higher\\RETAILS_HEIGHER_18-05-2026')
output_file='486705882_GROHE_08-06-2026_chaitanya.csv'
from pages.grohe_page import GrohePage
from utils.csv_writer import write_data


def test_grohe(page):

    grohe = GrohePage(page)

    grohe.open()

    grohe.accept_cookies()

    grohe.setup_filters()

    with open("city_list.csv",encoding="utf-8",newline='') as f:

        cities = csv.reader(f)

        for city in cities:

            city = city[0]

            grohe.search_city(city)

            count = grohe.get_result_count()

            for i in range(count):

                data = grohe.get_store_data(i)

                print(data)

                write_data(
                     "output.csv",
                     [
                        "",
                        "GROHE",
                        "",
                        "GROHE",
                        data["branch"],
                        data["address"],
                        "",
                        "",
                        "",
                        "",
                        data["contact"],
                        data["email"],
                        "",
                        "",
                        data["lat"],
                        data["lng"]
                    ]
                )