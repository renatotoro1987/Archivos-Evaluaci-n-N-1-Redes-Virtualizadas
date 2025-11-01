import json

ruta_json = "/home/devasc/labs/devnet-src/parsing/myfile.json"

try:
    with open(ruta_json) as json_file:
        ourjson = json.load(json_file)

        print("\n--- Datos obtenidos desde myfile.json ---")

        print("Claves disponibles en el archivo:")
        print(list(ourjson.keys()))

        token = ourjson.get("token") or ourjson.get("access_token") or ourjson.get("id_token")
        expires = ourjson.get("expires_in") or ourjson.get("expiry") or ourjson.get("expiration")

        if token:
            print("\nToken encontrado:", token)
        else:
            print("\n⚠️  No se encontró ninguna clave llamada 'token' o equivalente en el JSON.")

        if expires:
            print("Tiempo restante antes de caducar:", expires, "segundos")
        else:
            print("⚠️  No se encontró ninguna clave relacionada con expiración en el JSON.")

        print("-----------------------------------------\n")

except FileNotFoundError:
    print("❌ Error: No se encontró el archivo myfile.json en la ruta especificada.")
except json.JSONDecodeError:
    print("⚠️  Error: El archivo no contiene un formato JSON válido.")
except Exception as e:
    print(f"⚠️  Se produjo un error inesperado: {e}")
