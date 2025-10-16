# -*- coding: utf-8 -*-
"""
Created on Thu Feb  6 18:49:03 2025

@author: q1228

    niagara_falls = driver.find_element(By.XPATH,'//*[@id="list"]/div[2]/div/div/div[' + str(i) + ']/div/div[2]/p[2]')
    driver.execute_script("arguments[0].scrollIntoView(true);",niagara_falls)
    time.sleep(10)
    driver.find_element(By.XPATH,'//*[@id="list"]/div[2]/div/div/div[' + str(i) + ']/div/div[2]/p[2]').click()
    time.sleep(20)

"""

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from bs4 import BeautifulSoup
import requests
from datetime import datetime
import gc
import json

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


print(datetime.now())
path = 'C:\Program Files\Google\Chrome\Application/chrome.exe'
options = webdriver.ChromeOptions()
prefs = {
    'profile.default_content_setting_values':
        {
            'notifications': 2
            }
        }
options.add_experimental_option('prefs', prefs) 
options.add_argument("disable-infobars")         
        
driver = webdriver.Chrome(options=options)
driver.get('https://www.expovisitors.expo2025.or.jp/map')

article_region   =[] 
article_title  =[] 
article_during =[] 
article_time   =[] 
dict ={}


time.sleep(10)
driver.find_element(By.XPATH,'//*[@id="cookie-consent-modal"]/div/div/div/button[2]').click()

for i in range(148,186):
    time.sleep(15)
    driver.find_element(By.XPATH,'//*[@id="list-button"]/button').click()
    time.sleep(15)
        
    niagara_falls = driver.find_element(By.XPATH,'//*[@id="list"]/div[2]/div/div/div[' + str(i) + ']/div/div[2]/p[2]')
    driver.execute_script("arguments[0].scrollIntoView(true);",niagara_falls)
    time.sleep(20)
    driver.find_element(By.XPATH,'//*[@id="list"]/div[2]/div/div/div[' + str(i) + ']/div/div[2]/p[2]').click()
    time.sleep(15)

    article_region.append(driver.find_element(By.XPATH,'//*[@id="mainBlock"]/div[2]/div/div[1]').text)
    article_title.append(driver.find_element(By.XPATH,'//*[@id="mainBlock"]/div[2]/div/h1').text)
    article_during.append(driver.find_element(By.XPATH,'//*[@id="anchor-basic_info"]/section/div/table/tr[2]/td/ul/li').text)
    article_time.append(driver.find_element(By.XPATH,'//*[@id="anchor-basic_info"]/section/div/table/tr[4]/td/span').text)
    
    dict['Region'+ str(i)] = driver.find_element(By.XPATH,'//*[@id="mainBlock"]/div[2]/div/div[1]').text
    dict['Name'+ str(i)] = driver.find_element(By.XPATH,'//*[@id="mainBlock"]/div[2]/div/h1').text
    dict['During'+ str(i)] = driver.find_element(By.XPATH,'//*[@id="anchor-basic_info"]/section/div/table/tr[2]/td/ul/li').text
    dict['Time'+ str(i)] = driver.find_element(By.XPATH,'//*[@id="anchor-basic_info"]/section/div/table/tr[4]/td/span').text
    print(dict)    
    
    driver.back()
