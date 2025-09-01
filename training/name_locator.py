# import time
# from selenium import webdriver

# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)

# driver=webdriver.Chrome(opts)

# driver.get('https://www.instagram.com/')
# time.sleep(2)

# driver.find_element('name','username').send_keys('preeti')
# time.sleep(1)
# driver.find_element('name','password').send_keys('preeti@1234')

# eg-2
# import time
# from selenium import webdriver

# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)

# driver=webdriver.Chrome(opts)

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)

# driver.find_element('name','firstname').send_keys('preeti')
# time.sleep(1)
# driver.find_element('name','lastname').send_keys('lagna')
# time.sleep(1)
# driver.find_element('name','reg_email_ _').send_keys("preeti@1234")