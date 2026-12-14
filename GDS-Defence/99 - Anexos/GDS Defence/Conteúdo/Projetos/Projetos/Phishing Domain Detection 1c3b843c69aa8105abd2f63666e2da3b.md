# Phishing Domain Detection

Tags: Python tool

**Overview**

This project aims to detect potential phishing domains by analyzing various characteristics of the domain, such as its registration date and similarity to known legitimate domains. The script uses Python libraries to extract domain information, perform WHOIS lookups, and compare domains to detect suspicious activity.

**Features**

- **Domain Extraction:** Extracts the base domain from a given URL.
- **WHOIS Lookup:** Retrieves domain registration details to check the domain age.
- **Similarity Check:** Compares the domain with a list of known legitimate domains to detect potential phishing attempts.

**Requirements**

The project requires the following Python libraries:

- `requests`
- `beautifulsoup4`
- `tldextract`
- `python-whois`
- `fuzzywuzzy`

You can install these libraries using `pip` and the `requirements.txt` file provided.

**Installation**

1. **Clone the Repository:**
    
    ```
    git clone https://github.com/yourusername/phishing-domain-detection.git
    cd phishing-domain-detection
    
    ```
    

**Install Dependencies:**

Make sure you have pip installed. Then run: bash Copy code pip install -r requirements.txt Usage Update the Script: Replace the placeholder URL in phishing_detection.py with the URL you want to check.

**Run the Script:**

Execute the script using Python:

bash Copy code python phishing_detection.py The script will analyze the URL and print whether the domain might be a phishing domain based on its registration date and similarity to known legitimate domains.

**Customization**

Legitimate Domains: Modify the legit_domains list in phishing_detection.py to include more legitimate domains relevant to your needs. Detection Criteria: Adjust thresholds and conditions in the is_domain_suspicious and is_similar_to_legit_domain functions to refine detection accuracy. Contributing Feel free to open issues or submit pull requests if you have suggestions for improvements or fixes.

```python
import tldextract
import whois
from datetime import datetime
from fuzzywuzzy import fuzz

# Define your list of legitimate domains
legit_domains = ['google.com', 'facebook.com', 'twitter.com']

def extract_domain(url):
    """Extract the base domain from a URL."""
    ext = tldextract.extract(url)
    return f"{ext.domain}.{ext.suffix}"

def get_domain_info(domain):
    """Retrieve WHOIS information for a given domain."""
    try:
        w = whois.whois(domain)
        return w
    except Exception as e:
        print(f"Error retrieving WHOIS info for {domain}: {e}")
        return None

def is_domain_suspicious(domain_info):
    """Check if the domain is suspicious based on its registration age."""
    if domain_info and domain_info.creation_date:
        if isinstance(domain_info.creation_date, list):
            creation_date = domain_info.creation_date[0]
        else:
            creation_date = domain_info.creation_date
        age = (datetime.now() - creation_date).days
        return age < 30  # Example threshold for new domains
    return False

def is_similar_to_legit_domain(domain, legit_domains):
    """Check if the domain is similar to any known legitimate domains."""
    for legit in legit_domains:
        similarity = fuzz.ratio(domain, legit)
        if similarity > 80:  # Example threshold for similarity
            return True
    return False

def detect_phishing(url):
    """Detect if a given URL might be a phishing domain."""
    domain = extract_domain(url)
    print(f"Checking domain: {domain}")

    domain_info = get_domain_info(domain)
    
    if is_domain_suspicious(domain_info):
        print(f"[ALERT] {domain} might be a phishing domain: Newly registered")
    
    if is_similar_to_legit_domain(domain, legit_domains):
        print(f"[ALERT] {domain} might be a phishing domain: Similar to legitimate domain")
    
    if not (is_domain_suspicious(domain_info) or is_similar_to_legit_domain(domain, legit_domains)):
        print(f"{domain} seems to be normal.")

# Example usage
if __name__ == "__main__":
    url_to_check = 'http://goog1e.com'  # Replace with the URL you want to check
    detect_phishing(url_to_check)

```

This Python script is designed to detect potential phishing domains by checking if a given URL is suspicious or similar to well-known legitimate domains. Here’s a breakdown of each part:

1. **Imports**:
    - `tldextract`: Used to extract the base domain (e.g., `google.com`) from a URL.
    - `whois`: Retrieves WHOIS information, providing domain details like registration date.
    - `datetime`: Allows for date comparisons, specifically calculating domain age.
    - `fuzzywuzzy`: Contains functions to measure string similarity, helping to identify domains that look like legitimate ones.
2. **Legitimate Domains**:
    - A list, `legit_domains`, holds well-known domains to compare against for similarity checks (e.g., `google.com`, `facebook.com`).
3. **Functions**:
    - `extract_domain(url)`: Extracts and returns the base domain from a given URL (like `google.com` from `http://www.google.com`).
    - `get_domain_info(domain)`: Uses the `whois` library to retrieve WHOIS information about a domain. If an error occurs, it returns `None`.
    - `is_domain_suspicious(domain_info)`: Checks if a domain’s registration age is suspiciously new (default threshold is less than 30 days).
    - `is_similar_to_legit_domain(domain, legit_domains)`: Uses fuzzy matching to check if the domain is similar to any in `legit_domains`, with a similarity threshold of 80%.
    - `detect_phishing(url)`: Main function to check a URL. It:
        - Extracts the domain.
        - Retrieves WHOIS info and checks if the domain is newly registered.
        - Checks for similarity with legitimate domains.
        - Alerts if the domain meets any phishing criteria.
4. **Example Usage**:
    - The script runs `detect_phishing` on a sample URL, `http://goog1e.com`, which is likely a phishing domain designed to resemble `google.com`.

The program alerts if the URL:

- Is newly registered (possibly indicating a quick setup for phishing).
- Is similar to a legitimate domain name, which is a common tactic in phishing.

This approach helps identify potential phishing sites based on their registration age and similarity to trusted domains.