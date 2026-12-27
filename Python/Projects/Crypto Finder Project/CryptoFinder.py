# End of 2026 project

import os

try:
    import dotenv
    import requests

except ModuleNotFoundError:
    print('This is usually because the first run is not inside .venv, so simply just run it again.')
    exit()

env = dotenv.load_dotenv()


if env:
    userApiKey = os.getenv('coinGeckoKey')
else:
    userApiKey = input('Please enter your API key: ')

coinID = input('Please enter the cryptocurrency you would like to find: ').lower()

class FindPriceData:

    def __init__(self, userApiKey, coinID):
        self.userApiKey = userApiKey

        self.coinID = coinID

        self.url = f'{os.getenv('baseCoinGeckoURL')}/coins/{coinID}/history'

        self.url = f'{self.baseURL}/coins/{coinID}/history'

    def call(self):
        
        self.Session = requests.Session()

        self.Session.headers.update({'x-cg-demo-api-key': userApiKey})

        try:
            self.response = self.Session.get(self.url, 
                                            params= {'days': 30, 
                                                    'vs_currencies': 'gbp'}, 
                                            timeout= 7)
        except TimeoutError:
            print('Connection timed out')

        if self.response.status_code == 200:
            self.json = self.response.json()

            self.fetchData()

        elif self.response.status_code == 401:
            print('Invalid key.')

        else:
            print(f'Error with Coin Gecko (error code: {self.response.status_code})')


    def fetchData(self):
        pass