# Informe Técnico: Implementación Automatizada - Frigorífico del Sur SpA

## 1. Objetivo del proyecto
El objetivo de este proyecto fue incorporar y estandarizar un nuevo router a la red corporativa de la empresa Frigorífico del Sur SpA. Mediante herramientas de automatización, se aplicó la configuración base de manera segura y verificable, asegurando el cumplimiento (compliance).

## 2. Alcance
Se configuraron parámetros de gestión: hostname, banner, seguridad (NETCONF/RESTCONF), servidor NTP, y descripción e IP de interfaces. Quedan fuera del alcance enrutamiento dinámico y ACLs.

## 3. Infraestructura utilizada
* Estación de trabajo: DEVASC VM.
* Router del cliente: CSR1kv (IOS-XE).
* Herramientas: Ansible, pyATS, Python 3.

## 4. Tecnologías empleadas y justificación
* pyATS: Para tomar snapshots antes y después de los cambios.
* Ansible: Para aprovisionamiento idempotente.
* NETCONF/RESTCONF: Para validar configuración extrayendo XML y JSON.

## 5. Configuración aplicada
Hostname: RTR-FRIGOSUR, IP Loopback: 10.1.1.1, Descripcion: Enlace-WAN-Santiago, NTP: 1.1.1.1.

## 6. Resultados de validación
NETCONF: CONFORME. RESTCONF: CONFORME.

## 7. Conclusiones
El equipo fue aprovisionado exitosamente, verificado por auditoría y entregado a operaciones en estado CONFORME.
