import sys
import requests


def main():
    # Ensure correct number of arguments
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    # Validate Bitcoin amount
    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    # API request
    try:
        api_key = "c380b1905c7e6b92f6293850a7652e1beb0c36aa6d098025041d0e05d0db09b9"
        url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={api_key}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        price = float(data["data"]["priceUsd"])

    except requests.RequestException:
        sys.exit("Request failed")

    # Calculate total cost
    total = n * price

    # Output formatted result
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()