---
tipo: projeto
notion_id: 1c3b843c69aa81c1b836fae3c9e5e2dd
fonte_url: https://app.notion.com/p/1c3b843c69aa81c1b836fae3c9e5e2dd
titulo_original: Bitcoin Price Index
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Libraries
ultima_edicao_origem: '2025-03-27T17:39:22.971Z'
tags:
- area/programacao-e-automacao
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset4/bitcoin/bitcoin.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Bitcoin Price Index

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### bitcoin.py

[`pset4/bitcoin/bitcoin.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset4/bitcoin/bitcoin.py) · `73da0a6dccb7`

```python
import requests as rq
import sys

# Function to fetch the current Bitcoin price in USD from the Coindesk API
def get_price():
    try:
        r = rq.get('https://api.coindesk.com/v1/bpi/currentprice.json')
        return r.json()['bpi']['USD']['rate_float']
    except requests.exceptions.RequestException:
        sys.exit("Connection error")

# Main function to handle command-line arguments and print formatted Bitcoin prices
def main():
    try:
        # Check the number of command-line arguments
        if len(sys.argv) == 1:
            # If no arguments provided, get the current Bitcoin price
            price = get_price()
        elif len(sys.argv) == 3 and (sys.argv[1] == '-p' or sys.argv[1] == '--price'):
            # If two arguments provided with '-p' or '--price' flag, set the price to the specified value
            price = float(sys.argv[2])
            if price < 0:
                sys.exit("Price must be positive")
        else:
            try:
                # If one argument provided, calculate the Bitcoin price based on the specified multiplier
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

# Entry point to the script
if __name__ == "__main__":
    main()
"""
This script fetches the current Bitcoin price from the Coindesk API, 
and it can be run with optional command-line arguments to specify a custom price or a multiplier for the current price. 
It handles various error cases and prints formatted Bitcoin prices.
"""
```

^gh-6b157aec0901ea

### Material anterior da nota
<!-- fim-gds-git:fontes -->

[Bitcoin](https://en.wikipedia.org/wiki/Bitcoin) is a form of digitial currency, otherwise known as [cryptocurrency](https://en.wikipedia.org/wiki/Cryptocurrency). Rather than rely on a central authority like a bank, Bitcoin instead relies on a distributed network, otherwise known as a [blockchain](https://en.wikipedia.org/wiki/Blockchain), to record transactions.

Because there’s demand for Bitcoin (i.e., users want it), users are willing to buy it, as by exchanging one currency (e.g., USD) for Bitcoin.

In a file called <code>bitcoin.py</code>, implement a program that:

- Expects the user to specify as a command-line argument the number of Bitcoins, , that they would like to buy. If that argument cannot be converted to a <code>float</code>, the program should exit via <code>sys.exit</code> with an error message.
- Queries the API for the CoinDesk Bitcoin Price Index at [https://api.coindesk.com/v1/bpi/currentprice.json](https://api.coindesk.com/v1/bpi/currentprice.json), which returns a [JSON](https://en.wikipedia.org/wiki/JSON) object, among whose nested keys is the current price of Bitcoin as a <code>float</code>. Be sure to catch any [exceptions](https://requests.readthedocs.io/en/latest/api/#exceptions), as with code like:
  ```py
  import requests

  try:
      ...
  except requests.RequestException:
      ...
  ```
- Outputs the current cost of  Bitcoins in USD to four decimal places, using <code>,</code> as a thousands separator.
  - Recall that the <code>sys</code> module comes with <code>argv</code>, per [docs.python.org/3/library/sys.html#sys.argv](https://docs.python.org/3/library/sys.html#sys.argv).
  - Note that the <code>requests</code> module comes with quite a few methods, per [requests.readthedocs.io/en/latest](https://requests.readthedocs.io/en/latest/), among which are <code>get</code>, per [requests.readthedocs.io/en/latest/user/quickstart.html#make-a-request](https://requests.readthedocs.io/en/latest/user/quickstart.html#make-a-request), and <code>json</code>, per [requests.readthedocs.io/en/latest/user/quickstart.html#json-response-content](https://requests.readthedocs.io/en/latest/user/quickstart.html#json-response-content). You can install it with:
    

    ```py
    pip install requests
    ```
  - Note that CoinDesk’s API returns a JSON response like:
    

    ```json
    {
       "time":{
          "updated":"May 2, 2022 15:27:00 UTC",
          "updatedISO":"2022-05-02T15:27:00+00:00",
          "updateduk":"May 2, 2022 at 16:27 BST"
       },
       "disclaimer":"This data was produced from the CoinDesk Bitcoin Price Index (USD). Non-USD currency data converted using hourly conversion rate from openexchangerates.org",
       "chartName":"Bitcoin",
       "bpi":{
          "USD":{
             "code":"USD",
             "symbol":"&#36;",
             "rate":"38,761.0833",
             "description":"United States Dollar",
             "rate_float":38761.0833
          },
          "GBP":{
             "code":"GBP",
             "symbol":"&pound;",
             "rate":"30,827.6198",
             "description":"British Pound Sterling",
             "rate_float":30827.6198
          },
          "EUR":{
             "code":"EUR",
             "symbol":"&euro;",
             "rate":"36,800.2764",
             "description":"Euro",
             "rate_float":36800.2764
          }
       }
    }
    ```

    

    Solved code below:
    

    ```py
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
    

    1. <b>Importing Libraries:</b>
       - <b><code>requests as rq</code></b>: Imports the <b><code>requests</code></b> library and renames it as <b><code>rq</code></b> for easier use.
       - <b><code>sys</code></b>: Imports the <b><code>sys</code></b> module, which provides access to some variables used or maintained by the Python interpreter and functions that interact strongly with the interpreter.
    2. <b><code>get_price</code></b><b> Function:</b>
       - This function is responsible for fetching the current Bitcoin price from the Coindesk API.
       - It uses a try-except block to handle potential exceptions that might occur during the HTTP request.
       - Inside the try block:
         - It sends an HTTP GET request to the Coindesk API endpoint <b><code>'https://api.coindesk.com/v1/bpi/currentprice.json'</code></b>.
         - It extracts the Bitcoin price in USD from the JSON response using <b><code>r.json()['bpi']['USD']['rate_float']</code></b>.
       - In case of a connection error (handled by <b><code>rq.exceptions.RequestException</code></b>), the program exits with an error message indicating the issue.
    3. <b><code>main</code></b><b> Function:</b>
       - The main execution logic of the program.
       - It first checks the number of command-line arguments (<b><code>len(sys.argv)</code></b>):
         - If there is only one argument, it assumes the user wants the current Bitcoin price and calls <b><code>get_price()</code></b> to fetch and store the price.
         - If there are three arguments and the first one is either '-p' or '--price', it assumes the user provided a price as an argument and attempts to convert it to a float.
         - If there are other cases, it tries to calculate the price by multiplying the result of <b><code>get_price()</code></b> with the first command-line argument (assuming it's a numeric value).
       - It handles potential exceptions:
         - If the calculated or provided price is negative, it exits with an error message.
         - If there's a non-numeric input for the price, it exits with an error message.
       - If there's a <b><code>ValueError</code></b> anywhere in the try block, it exits with a usage message.
       - The commented line at the end (<b><code># Exit with code 1 on success</code></b>) indicates an intention to exit with code 1 on success, but it's currently commented out.
    4. <b><code>__main__</code></b><b> Block:</b>
       - This block ensures that the <b><code>main</code></b> function is executed only if the script is run directly (not imported as a module).
       - It calls the <b><code>main</code></b> function to start the execution of the program.

    

    The program fetches the Bitcoin price and performs calculations based on the user's command-line input, with appropriate error handling.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81c1-b836-fae3c9e5e2dd/29828cba-8199-4415-9142-312d8fee51b1?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=bitcoin.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8135bfebeb13fc9d7b39"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81d09b0ccbe3848f14a0"]
- **Exercise Number** — 6
- **Problem Set** — 4
- **Status** — Done
- **Tags** — ["Libraries"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/4/bitcoin/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81c1b836fae3c9e5e2dd)
