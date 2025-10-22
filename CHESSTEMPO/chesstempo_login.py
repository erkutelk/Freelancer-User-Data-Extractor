from page_object import PageObjectModel
from time import sleep
class Login(PageObjectModel):
    LOGIN_CARD_CLICK = '#ct-login-show-button'
    USER_NAME_TEXT = '[autocomplete="username"]'
    PASSWORD_TEXT = '[autocomplete="current-password"]'
    LOGIN_BUTTON = '#ct-21>span:nth-child(2)'

    def __init__(self, driver):
        '''Hem ChesTempo hem Login sınıfı PageObjectModel’den türediği için ikisi de ayrı WebDriver (tarayıcı) başlatıyor.
        Bu yüzden tek driver üzerinden tek driver olması için bunu kullanmamız gerekiyor
        '''
        self.driver = driver


    def login(self, name, password):
        try:
            self.click(self.LOGIN_CARD_CLICK)
            self.input_text(self.USER_NAME_TEXT, name)
            self.input_text_enter(self.PASSWORD_TEXT, password)
            sleep(2)# Diğer sayfaya geçiş yapması için gecikme ekledim

        except Exception as e:
            print('Bir hata meydana geldi', e)