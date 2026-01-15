import pygsheets
from bs4 import BeautifulSoup
import undetected_chromedriver as uc
import time

first_row = 3
first_column = 3
last_row = 5
last_column = 4
cnt_shops = last_column - first_column + 1

shops_list = ['5ka', 'samokat']


def price_5ka(soup):
    print('5ka')
    price_metas = soup.find_all('meta', itemprop='price')
    if price_metas:
        #price = price_meta['content']
        print(price_metas)
    else:
        print(0)



def price_samokat(soup):
    print('samokat')



shops_dict = {
    '5ka': price_5ka,
    'samokat': price_samokat,
}


def get_page(link, cur_shop):
    options = uc.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = uc.Chrome(options=options)
    driver.get(link)
    time.sleep(3)
    src = driver.page_source
    soup = BeautifulSoup(src, 'lxml')
    #print(soup)
    shops_dict[shops_list[cur_shop]](soup)
    if driver is not None:
        try:
            driver.close()
        except:
            pass


def read_links():
    gc = pygsheets.authorize(service_file='C:\\Users\\salij\\PycharmProjects\\prices\\secrets\\prices_secret.json')

    # Open spreadsheet and then worksheet
    sh = gc.open('Prices')
    wks = sh.sheet1
    #print(wks.cell('B2').value)
    products_links = wks.get_values(start=(first_row, first_column), end=(last_row, last_column), returnas='matrix')

    cur_shop = 0

    for product in products_links:
        for link in product:
            print(link)
            if link != '-':
                get_page(link, cur_shop)
                pass
            else:
                #  print('2')
                pass
            cur_shop = (cur_shop + 1) % cnt_shops


"""
# Update a cell with value (just to let him know values is updated ;) )
wks.update_value('A1', "Hey yank this numpy array")
my_nparray = np.random.randint(10, size=(3, 4))

# update the sheet with array
wks.update_values('A2', my_nparray.tolist())

# share the sheet with your friend
sh.share("myFriend@gmail.com")
"""
if __name__ == '__main__':
    read_links()
