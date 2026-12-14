import requests as rq
import sys

def get_price():
    try:
        r = rq.get('https://api.coindesk.com/v1/bpi/currentprice.json')
        return r.json()['bpi']['USD']['rate_float']
    except requests.exceptions.RequestException:
        sys.exit("Connection error")

def main():
    try:
        if len(sys.argv) == 1:
            price = get_price()
        elif len(sys.argv) == 3 and (sys.argv[1] == '-p' or sys.argv[1] == '--price'):
            price = float(sys.argv[2])
            if price < 0:
                sys.exit("Price must be positive")
        else:
            try:
                price = get_price()
                price = float(price) * float(sys.argv[1])
                formatted_price = "{:.4f}".format(price)
                formatted_price = float(formatted_price)
                print(f"${formatted_price:,}")  # Format with commas
            except ValueError:
                sys.exit("Price must be a number")
    except ValueError:
        sys.exit("Usage: python price.py [-p PRICE]")

    # Exit with code 1 on success

if __name__ == "__main__":
    main()


