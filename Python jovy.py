
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

stored_user = "admin"
stored_password_hash = hash_password("1234")

username = input("Username: ")
password = input("Password: ")

if not username or not password:
    print("Erro: campos vazios.")
    exit()

if len(password) < 4:
    print("Erro: password demasiado curta.")
    exit()

password_hash = hash_password(password)

if username == stored_user and password_hash == stored_password_hash:
    print("Login efetuado com sucesso!")
else:
    print("Acesso negado.")
