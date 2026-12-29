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
    userApiKey = input('Please enter your API key (leave empty if you do not have one): ')



class FindPriceDataWITHKEY:

    def checkUserExists():
        if userApiKey == '':
            key = False
        else:
            key = userApiKey

        return key
        

    def __init__(self, userApiKey, coinID, moneyCurrency):
        self.userApiKey = userApiKey

        self.coinID = coinID

        self.currency = moneyCurrency

        self.url = f'https://api.coingecko.com/api/v3/coins/{self.coinID}/market_chart'


    def call(self):
        
        self.Session = requests.Session()

        self.Session.headers.update({'x-cg-demo-api-key': userApiKey})

        try:
            self.response = self.Session.get(self.url, 
                                            params= { 
                                                     'vs_currency': self.currency, 
                                                     'days': 30,
                                                     'interval': 'daily', 
                                                     'precision': 2}, 
                                            timeout= 7)
        except TimeoutError:
            print('Connection timed out')

        if self.response.status_code == 200:
            self.json = self.response.json()

            self.prices = []
            self.highest = []
            self.traded = []

            for values in self.json['prices']:
                self.prices.append(values[1])

            for values in self.json['market_caps']:
                self.highest.append(values[1])

            for values in self.json['total_volumes']:
                self.traded.append(round(values[1]))

            self.outputData()

        elif self.response.status_code == 401:
            print('Invalid key.')

        else:
            print(f'Error with Coin Gecko (error code: {self.response.status_code})')


    def outputData(self):
        print()
        print(f'Prices: {self.currency.upper()} {self.prices}')

        print()
        print(f'Highest prices: {self.currency.upper()} {self.highest}')

        print()
        print(f'Amounts traded: {self.traded}')

        print()
        print('Unfortunatley, as of right now the Coin Gecko endpoint used only returns these three values, other endpoints do not do the historical charts the same way.')



key = FindPriceDataWITHKEY.checkUserExists()
    

def noKey():
        print('You have limited access to the data available.')
        # Put what will happen if the user has no key



while True:

    if __name__ == '__main__':

        if key == userApiKey:

            print()
            coinID = input('Please enter the cryptocurrency you would like to find: ').lower()

            print()
            moneyCurrency = input("Please enter your country's currency in 3 letters (eg, usd): ").lower()

            print()
            run = input(f'Do you want to find data on the last 30 days of {coinID}? (y/n): ').lower()

            while True:
                if run == 'y':

                    cryptoData = FindPriceDataWITHKEY(userApiKey, coinID, moneyCurrency)
                    cryptoData.call()

                    print()
                    redo = input('Do you want to do it again for a different currency? (y/n): ').lower()

                    if redo == 'y':

                        print()
                        coinID = input('What is the new currency: ').lower()
                            
                            
                        continue

                    elif redo == 'n':
                        exit()

                    else:
                        print()
                        print(f'{redo} is not valid!')
                        break
                            


                elif run == 'n':
                    exit()

                else:
                    print()
                    print(f'{run} is invalid!')
                    break

        elif key == False:
            noKey()
            break