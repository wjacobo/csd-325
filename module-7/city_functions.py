# Name: Walter Jacobo
# Date: November 2026
# Assignment: CSD325 Module 7.2 - Test Cases
# Purpose: Format city and country names into one string.





def city_country(city, country, population=None, language=None):
    """Return a formatted city and country with optional details."""
    location = f"{city.title()}, {country.title()}"

    if population is not None:
        location += f" - population {population}"

    if language is not None:
        location += f", {language.title()}"

    return location





# Print three sample results when running this file.
if __name__ == "__main__":
    print(city_country("santiago", "chile"))
    print(city_country("san antonio", "united states", 1500000))
    print(city_country("tokyo", "japan", 14000000, "japanese"))
