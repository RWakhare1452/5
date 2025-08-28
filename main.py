import requests
import random

def get_random_pokemon():
    pokemon_id = random.randint(1, 898)
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        name = data['name'].title()
        sprite = data['sprites']['front_default']
        types = [t["type"]["name"] for t in data["types"]]

        return f"🎲 {name}\n✨ Type(s): {', '.join(types)}\n🖼️ Sprite: {sprite}"
    else:
        return "Failed to retrieve Pokémon."

def main():
    print("Welcome to the Random Pokémon Generator!")

    while True:
        user_input = input("Press Enter to get a Pokémon or type 'exit' to quit: ")
        if user_input.lower() == 'exit':
            print("Goodbye, Trainer!")
            break
        pokemon = get_random_pokemon()
        print(pokemon)

if __name__ == "__main__":
    main()
