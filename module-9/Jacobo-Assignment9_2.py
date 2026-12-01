
# Name: Walter Jacobo
# Date: November 2026
# Assignment: CSD325 Module 9.2 - APIs
# Purpose: Test a connection to the Open Notify astronaut API.

import requests


def main():
    """Connect to the API and display the response status."""

    # API provided in the Module 9 assignment.
    url = "http://api.open-notify.org/astros.json"

    # Request information from the API.
    try:
        response = requests.get(url, timeout=15)

        # Display the HTTP response status.
        print("Open Notify Astronaut API")
        print(f"Status Code: {response.status_code}")


        if response.status_code == 200:
            print("Connection successful.")

            # Convert the API response into Python data.
            astronaut_data = response.json()

            # Display the number of astronauts in space.
            print(f"\nNumber of astronauts: {astronaut_data['number']}")
            print("\nAstronauts currently in space:")

            # Display each astronaut and their spacecraft.
            for astronaut in astronaut_data["people"]:
                print(f"{astronaut['name']} - {astronaut['craft']}")

        else:
            print("The API did not return a successful response.")

    except requests.RequestException as error:
        print(f"Connection error: {error}")


if __name__ == "__main__":
    main()
