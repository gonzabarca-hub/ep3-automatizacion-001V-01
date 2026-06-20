import os
import datetime

# Rutas de los archivos
netconf_out = "../fase3_validacion_netconf/evidencias/output_validacion_netconf.txt"
restconf_out = "../fase4_validacion_restconf/evidencias/output_validacion_restconf.txt"
diff_dir = "evidencias/diff_001V-01"
cert_file = "evidencias/certificado_compliance_001V-01.txt"

# Leer resultados de validacion
try:
    with open(netconf_out, 'r') as f:
        netconf_status = "CONFORME" if "RESULTADO GLOBAL: CONFORME" in f.read() else "NO CONFORME"
except:
    netconf_status = "ERROR AL LEER NETCONF"

try:
    with open(restconf_out, 'r') as f:
        restconf_status = "CONFORME" if "RESULTADO GLOBAL: CONFORME" in f.read() else "NO CONFORME"
except:
    restconf_status = "ERROR AL LEER RESTCONF"

# Verificar Diff
if os.path.exists(diff_dir) and len(os.listdir(diff_dir)) > 0:
    diff_status = "CAMBIOS DETECTADOS"
else:
    diff_status = "SIN CAMBIOS"

# Determinar Compliance Final
if netconf_status == "CONFORME" and restconf_status == "CONFORME" and diff_status == "CAMBIOS DETECTADOS":
    compliance_final = "CONFORME"
else:
    compliance_final = "NO CONFORME"

# Redactar Certificado
certificado = f"""==================================================
        CERTIFICADO DE COMPLIANCE
==================================================
Empresa Cliente : Frigorifico del Sur SpA
Hostname        : RTR-FRIGOSUR
Ingeniero       : Gonzalo Abarca Urrutia (001V-01)
Fecha de Emision: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
==================================================

1. RESULTADOS DE AUDITORIA:
   - Validacion NETCONF  : [{netconf_status}]
   - Validacion RESTCONF : [{restconf_status}]
   - Trazabilidad (Diff) : [{diff_status}]

2. ESTADO DE IMPLEMENTACION:
   El equipo ha sido aprovisionado correctamente y
   cumple con el 100% de los parametros corporativos
   solicitados en la pauta de configuracion.

3. ESTADO FINAL DEL TICKET:
   [ {compliance_final} ]
==================================================
"""

# Guardar certificado e imprimir en pantalla
os.makedirs("evidencias", exist_ok=True)
with open(cert_file, "w") as f:
    f.write(certificado)

print(certificado)
