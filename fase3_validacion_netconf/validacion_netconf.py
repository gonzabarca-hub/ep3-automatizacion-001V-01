import yaml
from ncclient import manager
import datetime
import socket
import os

# 1. Imprimir Metadatos
print("=== VALIDACION NETCONF ===")
print(f"Script: validacion_netconf.py")
print(f"Fecha/Hora: {datetime.datetime.now()}")
print(f"Hostname VM: {socket.gethostname()}")
print("==========================\n")

# 2. Cargar variables
with open("../vars/vars_001V-01.yaml", "r") as f:
    vars_data = yaml.safe_load(f)

v_host = vars_data['cliente']['hostname']
v_ip = vars_data['router']['loopback_ip']
v_mask = vars_data['router']['loopback_mask']
v_desc = vars_data['router']['descripcion_wan']
v_ntp = vars_data['router']['ntp_server']

# 3. Conectar a NETCONF y extraer datos
try:
    m = manager.connect(
        host=vars_data['router']['ip'],
        port=830,
        username=vars_data['router']['usuario'],
        password=vars_data['router']['password'],
        hostkey_verify=False,
        look_for_keys=False,
        allow_agent=False
    )

    netconf_filter = '''
    <filter>
      <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native"/>
    </filter>
    '''
    reply = m.get_config(source='running', filter=netconf_filter)
    xml_raw = reply.xml

    # Guardar XML crudo en evidencias
    os.makedirs("evidencias", exist_ok=True)
    with open("evidencias/rpc_reply_raw.xml", "w") as f:
        f.write(xml_raw)

    # 4. Validar Criterios
    criterios = 0
    
    print(f"Verificando Hostname ({v_host}): ", end="")
    if f"<hostname>{v_host}</hostname>" in xml_raw:
        print("[OK]")
        criterios += 1
    else:
        print("[FAIL]")

    print(f"Verificando IP Loopback ({v_ip}): ", end="")
    if f"<address>{v_ip}</address>" in xml_raw or f"<ip>{v_ip}</ip>" in xml_raw:
        print("[OK]")
        criterios += 1
    else:
        print("[FAIL]")

    print(f"Verificando Mascara Loopback ({v_mask}): ", end="")
    if f"<mask>{v_mask}</mask>" in xml_raw or f"<netmask>{v_mask}</netmask>" in xml_raw:
        print("[OK]")
        criterios += 1
    else:
        print("[FAIL]")

    print(f"Verificando Descripcion WAN ({v_desc}): ", end="")
    if f"<description>{v_desc}</description>" in xml_raw:
        print("[OK]")
        criterios += 1
    else:
        print("[FAIL]")

    print(f"Verificando Servidor NTP ({v_ntp}): ", end="")
    if f"name>{v_ntp}</" in xml_raw or f"address>{v_ntp}</" in xml_raw or f"ip>{v_ntp}</" in xml_raw:
        print("[OK]")
        criterios += 1
    else:
        print("[FAIL]")

    # 5. Imprimir Resultado Global
    print(f"\nCriterios cumplidos: {criterios}/5")
    if criterios == 5:
        print("RESULTADO GLOBAL: CONFORME")
    else:
        print("RESULTADO GLOBAL: NO CONFORME")

    m.close_session()

except Exception as e:
    print(f"Error de conexion o ejecucion: {e}")
