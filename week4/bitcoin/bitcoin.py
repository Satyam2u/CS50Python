import sys, requests

def main():
        if len(sys.argv) == 1:
            sys.exit("Missing command-line argument")
        try:
            bitcoin = float(sys.argv[1])
            print(f"${calculated_bitcoin_price(bitcoin):,.4f}")
        except ValueError:
            sys.exit("Command-line argument is not a number")

def calculated_bitcoin_price(bitcoin):
    try:
        api_key = "c54b1834eeaaf73c67ebece19c6f1d56de31766c76b7eb3ce8df38d8b79b0b35"
        response = requests.get(
            "https://rest.coincap.io/v3/assets/bitcoin?apiKey=" + api_key
        )
        price_usd = response.json()["data"]["priceUsd"]
        return float(price_usd) * bitcoin
    except requests.RequestException:
        sys.exit("API request failed" )
main()
