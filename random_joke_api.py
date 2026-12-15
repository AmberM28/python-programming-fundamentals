"""
Random Joke API Client
Retrieve random jokes from a public API with optional category selection.
"""

import json
import requests


def get_categories():

    try:
        response = requests.get("https://api.chucknorris.io/jokes/categories", timeout=15) #Fetches available categories from the Chuck Norris API.
        response.raise_for_status() #check response is successful
        return json.loads(response.text)  #convert json string to python list & return categories
    except requests.exceptions.RequestException as err: #error message
        print(f"Error fetching categories: {err}")
        return []


def get_joke(category="dev"): #default to dev category
    url = f"https://api.chucknorris.io/jokes/random?category={category}"  # URL Chuck Norris joke categories
    try:
        response = requests.get(url, timeout=15) #request to API
        response.raise_for_status() #Check call was successful
        data = json.loads(response.text) #parse json
        return data["value"] #reutrn text found under value in json
    except requests.exceptions.RequestException as err: #error message
        return f"Error fetching joke: {err}"


def ask_user_to_continue():

    while True:    #Asks the user if they want to continue.
        choice = input("Would you like another joke? (Y/N): ").strip().lower() #strips leading space and lowercase
        if choice in ["y", "yes"]: #can input Y or yes
            return True
        elif choice in ["n", "no"]:  #can input N or no
            return False
        else:
            print("Invalid input. Please enter 'Y' for yes or 'N' for no.") #error if something else is entered


def main():
    print("Welcome to the Chuck Norris Jokes:")

    categories = get_categories()
    if not categories:
        print("Could not retrieve joke categories. Exiting program.")
        return

    use_custom_category = input("To choose a joke category enter Y for list of options or enter N to pull from default dev category?: ").strip().lower()
    selected_category = "dev"

    if use_custom_category in ["y", "yes"]:
        print("Available categories:", ", ".join(categories))
        while True:
            selected_category = input("Enter a category from the list: ").strip().lower()
            if selected_category in categories:
                break
            else:
                print("Invalid category. Please choose from the list provided.")

    while True:
        joke = get_joke(selected_category)
        print("Chuck Norris joke to make you laugh:")
        print(joke)
        print()

        if not ask_user_to_continue():
            print("Thank you for using program, hope you laughed")
            break


if __name__ == "__main__":
    main()