from page_object import PageObjectModel
import requests
class LichessLogin(PageObjectModel):
    LOGIN_NAME = '[name="username"]'
    LOGIN_PASSWORD = '[name="password"]'
    GIRIS_BUTTON='.auth-login .submit.button:nth-child(3)'

    def __init__(self,driver,name,password):
        self.driver=driver
        self.name=name
        self.password=password

    def login(self):
        try:
            self.input_text(self.LOGIN_NAME, self.name)
            self.input_text_enter(self.LOGIN_PASSWORD,self.password)
            
            import time
            time.sleep(0.5)
        except Exception as e:
            print('Bir hata meydana geldi', e)

