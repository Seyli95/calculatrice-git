"""Module d'authentification - calculatrice securisee"""

#Dictionnaire des utilisateurs (simulation simple)
USERS={
    "admin": "password123",
    "user": "calc2025"

}

def login(username: str, password: str) -> bool:
    return USERS.get(username) == password
    
def logout(username: str) -> str:
    return f"Au revoir, {username} !"