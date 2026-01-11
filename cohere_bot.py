import requests

# --- CONFIG ---
TSHOCK_HOST = "TU_IP_DEL_SERVIDOR"    # ejemplo: "123.45.67.89"
TSHOCK_PORT = 7878
TSHOCK_PASSWORD = "TU_CONTRASEÑA_DEL_ADMIN"
COHERE_API_KEY = "TU_API_KEY_AQUI"

# Función para generar respuesta con Cohere
def get_cohere_response(message):
    url = "https://api.cohere.ai/generate"
    headers = {
        "Authorization": f"Bearer {COHERE_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "command-xlarge-nightly",
        "prompt": message,
        "max_tokens": 50
    }
    response = requests.post(url, headers=headers, json=data)
    return response.json()["generations"][0]["text"]

# Función para enviar mensaje al chat de Terraria
def send_to_terraria(message):
    url = f"http://{TSHOCK_HOST}:{TSHOCK_PORT}/v3/server/command"
    headers = {"Authorization": f"Basic {TSHOCK_PASSWORD}"}
    payload = {"Command": f"say [Bot] {message}"}
    requests.post(url, headers=headers, json=payload)

# Ejemplo simple
while True:
    player_message = input("Mensaje del jugador: ")  # en producción: leer desde webhook o base de datos
    response = get_cohere_response(player_message)
    send_to_terraria(response)
