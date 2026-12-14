# Bitcoin Price Index

Tags: Libraries
.py/file: ../../../../../../attachments/29828cba-8199-4415-9142-312d8fee51b1/bitcoin.py
Exercise Number: 6
Problem Set: 4
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/4/bitcoin/

[Bitcoin](https://en.wikipedia.org/wiki/Bitcoin) is a form of digitial currency, otherwise known as [cryptocurrency](https://en.wikipedia.org/wiki/Cryptocurrency). Rather than rely on a central authority like a bank, Bitcoin instead relies on a distributed network, otherwise known as a [blockchain](https://en.wikipedia.org/wiki/Blockchain), to record transactions.

Because there’s demand for Bitcoin (i.e., users want it), users are willing to buy it, as by exchanging one currency (e.g., USD) for Bitcoin.

In a file called `bitcoin.py`, implement a program that:

- Expects the user to specify as a command-line argument the number of Bitcoins, , that they would like to buy. If that argument cannot be converted to a `float`, the program should exit via `sys.exit` with an error message.
- Queries the API for the CoinDesk Bitcoin Price Index at [https://api.coindesk.com/v1/bpi/currentprice.json](https://api.coindesk.com/v1/bpi/currentprice.json), which returns a [JSON](https://en.wikipedia.org/wiki/JSON) object, among whose nested keys is the current price of Bitcoin as a `float`. Be sure to catch any [exceptions](https://requests.readthedocs.io/en/latest/api/#exceptions), as with code like:
    
    ```python
    import requests
    
    try:
        ...
    except requests.RequestException:
        ...
    ```
    
- Outputs the current cost of  Bitcoins in USD to four decimal places, using `,` as a thousands separator.
    - Recall that the `sys` module comes with `argv`, per [docs.python.org/3/library/sys.html#sys.argv](https://docs.python.org/3/library/sys.html#sys.argv).
    - Note that the `requests` module comes with quite a few methods, per [requests.readthedocs.io/en/latest](https://requests.readthedocs.io/en/latest/), among which are `get`, per [requests.readthedocs.io/en/latest/user/quickstart.html#make-a-request](https://requests.readthedocs.io/en/latest/user/quickstart.html#make-a-request), and `json`, per [requests.readthedocs.io/en/latest/user/quickstart.html#json-response-content](https://requests.readthedocs.io/en/latest/user/quickstart.html#json-response-content). You can install it with:
        
        
        ```python
        pip install requests
        ```
        
    - Note that CoinDesk’s API returns a JSON response like:
        
        
        ```json
        {
           **"time"**:{
              **"updated"**:"May 2, 2022 15:27:00 UTC",
              **"updatedISO"**:"2022-05-02T15:27:00+00:00",
              **"updateduk"**:"May 2, 2022 at 16:27 BST"
           },
           **"disclaimer"**:"This data was produced from the CoinDesk Bitcoin Price Index (USD). Non-USD currency data converted using hourly conversion rate from openexchangerates.org",
           **"chartName"**:"Bitcoin",
           **"bpi"**:{
              **"USD"**:{
                 **"code"**:"USD",
                 **"symbol"**:"&#36;",
                 **"rate"**:"38,761.0833",
                 **"description"**:"United States Dollar",
                 **"rate_float"**:38761.0833
              },
              **"GBP"**:{
                 **"code"**:"GBP",
                 **"symbol"**:"&pound;",
                 **"rate"**:"30,827.6198",
                 **"description"**:"British Pound Sterling",
                 **"rate_float"**:30827.6198
              },
              **"EUR"**:{
                 **"code"**:"EUR",
                 **"symbol"**:"&euro;",
                 **"rate"**:"36,800.2764",
                 **"description"**:"Euro",
                 **"rate_float"**:36800.2764
              }
           }
        }
        ```
        
        Solved code below:
        
        ```python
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
        ```
        
        Explanation:
        
        1. **Importing Libraries:**
            - **`requests as rq`**: Imports the **`requests`** library and renames it as **`rq`** for easier use.
            - **`sys`**: Imports the **`sys`** module, which provides access to some variables used or maintained by the Python interpreter and functions that interact strongly with the interpreter.
        2. **`get_price` Function:**
            - This function is responsible for fetching the current Bitcoin price from the Coindesk API.
            - It uses a try-except block to handle potential exceptions that might occur during the HTTP request.
            - Inside the try block:
                - It sends an HTTP GET request to the Coindesk API endpoint **`'https://api.coindesk.com/v1/bpi/currentprice.json'`**.
                - It extracts the Bitcoin price in USD from the JSON response using **`r.json()['bpi']['USD']['rate_float']`**.
            - In case of a connection error (handled by **`rq.exceptions.RequestException`**), the program exits with an error message indicating the issue.
        3. **`main` Function:**
            - The main execution logic of the program.
            - It first checks the number of command-line arguments (**`len(sys.argv)`**):
                - If there is only one argument, it assumes the user wants the current Bitcoin price and calls **`get_price()`** to fetch and store the price.
                - If there are three arguments and the first one is either '-p' or '--price', it assumes the user provided a price as an argument and attempts to convert it to a float.
                - If there are other cases, it tries to calculate the price by multiplying the result of **`get_price()`** with the first command-line argument (assuming it's a numeric value).
            - It handles potential exceptions:
                - If the calculated or provided price is negative, it exits with an error message.
                - If there's a non-numeric input for the price, it exits with an error message.
            - If there's a **`ValueError`** anywhere in the try block, it exits with a usage message.
            - The commented line at the end (**`# Exit with code 1 on success`**) indicates an intention to exit with code 1 on success, but it's currently commented out.
        4. **`__main__` Block:**
            - This block ensures that the **`main`** function is executed only if the script is run directly (not imported as a module).
            - It calls the **`main`** function to start the execution of the program.
        
        The program fetches the Bitcoin price and performs calculations based on the user's command-line input, with appropriate error handling.