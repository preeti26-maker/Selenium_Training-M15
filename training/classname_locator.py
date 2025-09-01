# import time
# from selenium import webdriver

# driver=webdriver.Firefox()

# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)

# driver.find_element('class name','ico-register').click()
# time.sleep(2)
# driver.find_element('class name','ico-login').click()
# time.sleep(2)
# driver.find_element('class name','ico-cart').click()
# time.sleep(2)

# eg-2
# import time
# from selenium import webdriver

# driver=webdriver.Firefox()

# driver.get('https://testautomatice.blogspot.com')
# time.sleep(2)
# driver.find_element('class name','form-control').send_keys('preeti')
# time.sleep(1)
# driver.find_element('class name','form-control').send_keys('preeti@gmail.com')

# eg-3
# after replacing space with dot(.)
# import time
# from selenium import webdriver

# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach",True)

# driver=webdriver.Chrome(opts)

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)

# driver.find_element('class name','inputtext._58mg._5dba._2ph-').send_keys('preeti')
# time.sleep(1)