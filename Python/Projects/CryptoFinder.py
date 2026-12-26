# This is my new year project, this program asks for a cryptocurrency and gives you all the details

# You will need to install requests
import requests

def main():
    url = 'https://api.coingecko.com/api/v3/simple/price'

    userCoin = input('Enter a crypto currency: ').lower()
    print()

    response = Session.get(url, 
                           params= {'ids': userCoin, 
                                    'vs_currencies': 'gbp', 
                                    'include_24hr_vol': 'true', 
                                    'include_24hr_change': 'true'}, 
                            timeout= 7)
     
    try:
        if response.status_code == 200:
            print('Connection successful.')
            print()

            jsonResponse = response.json()

            print(f"|{'Coin':<25}|{'Price(£)':<25}|{'Change (% in last 24hrs)':<25}|{'Amount sold (last 24hrs)':<25}")
            print('-' * 90)
            print()

            value = jsonResponse[userCoin]['gbp']
            change = jsonResponse[userCoin]['gbp_24h_change']
            traded = jsonResponse[userCoin]['gbp_24h_vol']

            print(f"|{userCoin.capitalize():<25}|£ {value:<23.2f}|% {change:<+23.3f}|{traded:<25,.0f}")
            print()

        else:
            print(f'Error when connecting to Coin Gecko (error code: {response.status_code}).')

    except TimeoutError:
        print('Connection to Coin Gecko timed out ')



with requests.Session() as Session:
    Session.headers.update(({'Accept': 'application/json'}))

    if __name__ == '__main__':
        main()