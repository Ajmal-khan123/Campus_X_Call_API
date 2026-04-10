import requests 

base_url="https://pokeapi.co/api/v2/pokemon/pikachu"

# here we will create a function 
def get_pokeman_info(name):
    url=f"{base_url}/pokemon/{name}"
    response=requests.get(url)

    if response.status_code == 200:
        poke_data=response.json()
        print(poke_data)
    else:
        print(f"failed to Retrieved data from{response.status_code}")

        poke_man_name="Pikachu"
        poke_man_info=get_pokeman_info(poke_man_name)
        

        if poke_man_info:
            print(f"{poke_man_info["name"]}")
            print(f"{poke_man_info[id]}")