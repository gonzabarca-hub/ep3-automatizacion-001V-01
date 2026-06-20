import requests
import yaml
import json
import datetime
import socket
import os
import urllib3

# Desactivar advertencias de certificados autofirmados
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 1. Imprimir Metadatos
print("=== VALIDACION RESTCONF ===")
print(f"Script: validacion_restconf.py")
print(f"Fecha/Hora: {datetime.datetime.now()}")
print(f"Hostname VM: {socket.gethostname()}")
print("===========================\n")

# 2. Cargar variables
with open("../vars/vars_001V-01.yaml", "r") as f:
    vars_data = yaml.safe_load(f)

ip_router = vars_data['router']['ip']
auth = (vars_data['router']['usuario'], vars_data['router']['password'])
headers = {"Accept": "application/yang-data+json"}
base_url = f"https://{ip_router}/restconf/data"

# 3. Definir los endpoints y lo que esperamos encontrar
endpoints = {
    "Hostname": {
        "url": f"{base_url}/Cisco-IOS-XE-native:native/hostname",
        "file": "get_hostname.json",
        "expected": vars_data['cliente']['hostname']
    },
    "IP Loopback": {
        "url": f"{base_url}/ietf-interfaces:interfaces/interface=Loopback{vars_data['router']['loopback_id']}",
        "file": "get_loopback.json",
        "expected": vars_data['router']['loopback_ip']
    },
    "Descripcion WAN": {
        "url": f"{base_url}/ietf-interfaces:interfaces/interface=GigabitEthernet1",
        "file": "get_interfaces.json",
        "expected": vars_data['router']['descripcion_wan']
    },
    "Servidor NTP": {
        "url": f"{base_url}/Cisco-IOS-XE-native:native/ntp",
        "file": "get_ntp.json",
        "expected": vars_data['router']['ntp_server']
    }
}

# 4. Ejecutar validaciones
os.makedirs("evidencias/responses", exist_ok=True)
criterios = 0

for key, data in endpoints.items():
    print(f"Verificando {key} ({data['expected']}): ", end="")
    try:
        # Peticion GET
        resp = requests.get(data['url'], auth=auth, headers=headers, verify=False)
        
        if resp.status_code == 200:
            resp_data = resp.json()
            # Guardar JSON en evidencias
            with open(f"evidencias/responses/{data['file']}", "w") as f:
                json.dump(resp_data, f, indent=4)
                
            # Validar si el valor esperado esta en la respuesta
            resp_str = json.dumps(resp_data)
            if data['expected'] in resp_str:
                print("[OK]")
                criterios += 1
            else:
                print("[FAIL]")
        else:
            print(f"[FAIL] - Status Code: {resp.status_code}")
    except Exception as e:
        print(f"[FAIL] - Error de conexion: {e}")

# 5. Imprimir Resultado Global
print(f"\nCriterios cumplidos: {criterios}/4")
if criterios == 4:
    print("RESULTADO GLOBAL: CONFORME")
else:
    print("RESULTADO GLOBAL: NO CONFORME")
