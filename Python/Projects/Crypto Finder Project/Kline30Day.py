import requests

def findValue():

    url = 'https://api.binance.com/api/v3/klines'

    userCoin = input('Enter a crypto currency (enter the id (eg, btc for bitcoin) and then add usdt no spaces): ').upper()

    try:
        response = Session.get(url, 
                            params= {'symbol': userCoin,  
                                        'interval': '1d', 
                                        'limit': '30'}, 
                            timeout= 7)
    except TimeoutError:
        print('Connection timed out.')

    if response.status_code == 200:

        jsonResponse = response.json()

        prices = []
        for price in jsonResponse:

            prices.append(float(price[4]))

        avg = sum(prices) / 30
        highest = max(prices)
        lowest = min(prices)

        return avg, highest, lowest

    else:
        print(f'An error occured with Binance (error code: {response.status_code}).')
        return None, None, None


def convert():

    url = 'https://api.frankfurter.dev/v2/rates'

    response = Session.get(url, 
                           params= {'base': 'USD', 
                                    'quotes': 'GBP'})
    
    if response.status_code == 200:

        jsonResponse = response.json()

        rate = jsonResponse[0]['rate']

        gbpAvg = avg * rate
        gbpHigh = highest * rate
        gbpLow = lowest * rate

        return gbpAvg, gbpHigh, gbpLow

    else:
        print(f'An error occured with Frankfurter (error code: {response.status_code}).')
        return None, None, None


def output():
    
    print('     30 day bitcoin summary     ')
    print('-' * 32)

    print(f'Average price over 30 days: £ {gbpAvg:.2f}')
    print(f'Highest price over 30 days: £ {gbpHigh:.2f}')
    print(f'Lowest price over 30 days:  £ {gbpLow:.2f}')


with requests.Session() as Session:
    Session.headers.update({'Accept': 'application/json'})

    if __name__ == '__main__':
        avg, highest, lowest = findValue()
        gbpAvg, gbpHigh, gbpLow = convert()
        output()

    else:
        print('Script ran on uknown name.')