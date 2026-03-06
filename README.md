# Caso Práctico 2: Automatización de Despliegues en Entornos Cloud

Este repositorio contiene la solución completa para el Caso Práctico 2 de la asignatura, enfocada en la automatización de la infraestructura y el despliegue de aplicaciones en contenedores dentro del ecosistema de Microsoft Azure.

## Estructura del Proyecto

El proyecto se divide en 4 componentes principales:

1. **`terraform/`:** Contiene los ficheros de Infraestructura como Código (IaC) para provisionar los recursos necesarios en Azure (Grupo de Recursos, ACR, Red Virtual, Máquina Virtual y Cluster de Kubernetes AKS).
2. **`ansible/`:** Contiene los playbooks y la configuración necesaria (incluyendo un inventario dinámico con soporte Python) para realizar la instalación y despliegue automatizado sobre la infraestructura provisionada.
3. **`app-podman/`:** Contiene el código, la configuración (Nginx) y el Dockerfile para desplegar una aplicación web segura (HTTPS + Basic Auth) utilizando Podman.
4. **`app-k8s/`:** Contiene el código fuente (Python/Flask), el Dockerfile y los manifiestos de Kubernetes para desplegar una aplicación que utiliza almacenamiento persistente sobre AKS.

---

## 🛠 Pre-requisitos

Para ejecutar este proyecto en tu entorno local (tu máquina de control), necesitas tener instaladas las siguientes herramientas:

* [Azure CLI (az-cli)](https://docs.microsoft.com/es-es/cli/azure/install-azure-cli) - Para autenticarte contra tu entorno Cloud.
* [Terraform](https://www.terraform.io/downloads.html) - Para provisionar la infraestructura.
* [Ansible](https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html) - Para ejecutar las recetas de automatización.
* (Opcional) Colecciones y librerías de Python para Ansible:
  * `pip3 install kubernetes` (Para que Ansible conecte con la API de Kubernetes)
  * `ansible-galaxy collection install -r ansible/requirements.yml`

---

## 🚀 Guía de Despliegue (Paso a Paso)

Todo el despliegue se lanza **desde tu máquina local**, no es necesario aprovisionar ni interactuar con la consola web de Azure de manera manual.

### 1. Iniciar sesión en Azure
Antes de lanzar nada, debes asegurarte de estar logado en la CLI de tu entorno de Azure:
```bash
az login
```

### 2. Creación de la Infraestructura (Terraform)
La infraestructura base engloba la máquina virtual, las subredes, el ACR y el cluster de Kubernetes.
```bash
cd terraform/
terraform init
terraform apply -auto-approve
```
*> ⏳ Nota: El aprovisionamiento puede tardar alrededor de 10 minutos (principalmente por la creación del cluster AKS).*

### 3. Automatización de Servidores y Contenedores (Ansible)
Una vez finalizado Terraform, la infraestructura existe pero está "vacía". Usaremos Ansible para inyectarle el motor Podman, construir las imágenes, subirlas al Azure Container Registry (ACR) y lanzarlas tanto en la VM como en AKS.
```bash
cd ../ansible/
# Asegúrate de instalar las colecciones antes de ejecutar, si no lo has hecho ya:
# ansible-galaxy collection install -r requirements.yml

ansible-playbook site.yml
```
*> ✨ Nota: Ansible usará nuestro script de inventario `inventory.py` para leer en tiempo real las IPs y contraseñas secretas directamente del output de Terraform, enlazando ambos sistemas sin intervención humana.*

---

## 🧪 Pruebas y Validación

Al finalizar la ejecución del playbook, obtendrás salidas de IPs en tu terminal (puedes verificarlas ejecutando `terraform output` dentro del directorio de terraform).

### A. Para verificar la Aplicación Web en Podman (VM)
1. Navega a la IP Pública de la Máquina en tu navegador web, usando el prefijo seguro: `https://<IP_DE_LA_VM>`
2. Recibirás un aviso de certificado autofirmado (Acéptalo).
3. Introduce las credenciales básicas de seguridad que inyectamos en Nginx:
   - **Usuario**: `alumno`
   - **Contraseña**: `password`

### B. Para verificar la Aplicación Persistente en Kubernetes (AKS)
1. Dado que el servicio es de tipo `LoadBalancer`, tomará un par de minutos a Azure asignar una IP pública final a tu K8s.
2. Identifica la IP solicitando a K8s con `kubectl`:
   ```bash
   kubectl get svc cp2-app-svc --kubeconfig=./ansible/kubeconfig_aks
   ```
3. Entra desde tu navegador web: `http://<IP_LOADBALANCER>`
4. Refresca la página varias veces; verás como el contador asciende gracias a que Python escribe cada visita persistíendolo en el PersistentVolumeClaim enlazado de disco de Azure.

---
## Licencia
Protegido y distribuido bajo la licencia `MIT License`.
