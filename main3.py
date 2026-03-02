from js import document

players = [
    "Aguilar", "Aclaro", "Amante", "Banzali", "Bulo", "Bunado",
    "Co", "Catam", "Casimiro", "Dhaliwal", "Flores E.", "Flores S.",
    "Gill", "Ignacio", "Lajom", "Lim", "Lucas", "Matig-a",
    "Mendez", "Medina", "Misa", "Miguel", "Mandia",
    "Ombao", "Osea", "Santos", "Sumndad", "Taguibao",
    "Tiu", "Tomas", "Uy", "Woo"
]

def list_players(event):
    player_list = document.getElementById("player_list")
    player_list.innerHTML = ""   

#For List
    for player in players:
        player_list.innerHTML += f"<li>{player}</li>"