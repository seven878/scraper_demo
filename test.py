import time
from selenium import webdriver
from pycparser.c_ast import Continue
from selenium.webdriver.common.by import By
from selenium.webdriver.chromium.options import ChromiumOptions
from selenium.webdriver.chrome.service import Service as EdgeService
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import requests

import DBUtil
import Util


def sm(t:int):
    time.sleep(t)


def get_driver():
    exe_path = r'D:\environment\edgedriver_win64\msedgedriver.exe'
    options = webdriver.EdgeOptions()
    service = EdgeService(executable_path=exe_path)
    driver = webdriver.Edge(options=options, service=service)
    return driver

def read_page(driver:webdriver.Edge,tar_url):
    data={}
    # 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'
    # Util.wait_page_fully_loaded(driver)
    driver.get(tar_url)
    left=driver.find_element(By.XPATH,'//div[@class="col-sm-6"]')
    img_src=left.find_element(By.TAG_NAME, 'img').get_attribute('src')
    data['img_src']=img_src
    right=driver.find_element(By.XPATH,'//div[@class="col-sm-6 product_main"]')
    data['title']=right.find_element(By.TAG_NAME, 'h1').text
    data['price']=driver.find_element(By.XPATH,'//p[@class="price_color"]').text
    data['status']=driver.find_element(By.XPATH,'//p[@class="instock availability"]').text
    data['description']=driver.find_element(By.XPATH,'//article[@class="product_page"]').find_element(By.TAG_NAME, 'p').text
    data['upc']=driver.find_element(By.XPATH,'//table[@class="table table-striped"]/tbody/tr[1]/td').text
    return data

def read_list(driver:webdriver.Edge,tar_url):
    href_list=[]
    driver.get(tar_url)
    ol=driver.find_elements(By.XPATH,'//ol/li')
    for li in ol:
        href=li.find_element(By.TAG_NAME, 'a').get_attribute('href')
        href_list.append(href)
    return href_list


#   //ul[@class="nav nav-list"]//ul/li/a
url_list=[]
driver = get_driver()
driver.get('https://books.toscrape.com/catalogue/category/books_1/index.html')
i= 0
for li in driver.find_element(By.XPATH,'//ul[@class="nav nav-list"]//ul').find_elements(By.TAG_NAME, 'li'):
    i+=1
    if i==2:break
    href = li.find_element(By.TAG_NAME, 'a').get_attribute('href')
    url_list.append(href)
data=[]
for url in url_list:
    for href in read_list(driver,url):
        dat=read_page(driver,href)
        img_name=rf"../imgfolder/{dat['title']}{int(time.time() * 1000)}.jpg"
        resp = requests.get(dat['img_src'])
        with open(img_name,'wb') as f:
            f.write(resp.content)
            f.flush()
            f.close()
        dat['img_path']=img_name
        dat.pop('img_src')
        data.extend(dat)

DBUtil.write_data(data)
