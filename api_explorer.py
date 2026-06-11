import requests

BASE_URL = "https://pokeapi.co/api/v2/pokemon/"

def fetch_pokemon(name: str):
    url = f"{BASE_URL}{name.lower()}"
    response = requests.get(url)

    # Handle success
    if response.status_code == 200:
        data = response.json()

        name = data["name"]
        height = data["height"]
        weight = data["weight"]

        types = [t["type"]["name"] for t in data["types"]]
        types_str = ", ".join(types)

        print(f"--- {name} ---")
        print(f"Height: {height}")
        print(f"Weight: {weight}")
        print(f"Types: {types_str}\n")

    # Handle not found
    elif response.status_code == 404:
        print(f"--- {name} ---")
        print(f"Error: Pokémon '{name}' not found (Status 404). Check your spelling!\n")

    # Handle other errors
    else:
        print(f"--- {name} ---")
        print(f"Error: Something went wrong (Status {response.status_code}).\n")


def main():
    pokemon_list = ["pikachu", "charizard", "bulbasaur", "pikacu"]

    for pokemon in pokemon_list:
        fetch_pokemon(pokemon)


if __name__ == "__main__":
    main()