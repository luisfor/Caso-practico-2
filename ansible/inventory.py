#!/usr/bin/env python3
import json
import subprocess
import os
import sys

def main():
    try:
        # Nos movemos al directorio de Terraform para extraer sus salidas automáticas
        script_dir = os.path.dirname(os.path.realpath(__file__))
        tf_dir = os.path.join(script_dir, "../terraform")
        os.chdir(tf_dir)
        
        # Ejecutamos el comando de Terraform y recuperamos el JSON generado
        out = subprocess.check_output(["terraform", "output", "-json"])
        tf_data = json.loads(out)
        
        vm_ip = tf_data["vm_public_ip"]["value"]
        
        inventory = {
            "all": {
                "hosts": [vm_ip],
                "vars": {
                    "ansible_user": "azureuser",
                    "ansible_ssh_private_key_file": "../terraform/cp2_ssh_key.pem",
                    "ansible_ssh_common_args": "-o StrictHostKeyChecking=no",
                    "acr_login_server": tf_data["acr_login_server"]["value"],
                    "acr_admin_username": tf_data["acr_admin_username"]["value"],
                    "acr_admin_password": tf_data["acr_admin_password"]["value"],
                    "resource_group_name": tf_data["resource_group_name"]["value"],
                    "aks_cluster_name": tf_data["aks_cluster_name"]["value"],
                    "kube_config_b64": tf_data.get("kube_config", {}).get("value", "") # En caso de necesitarse para conectar k8s
                }
            },
            # Definimos un grupo específico para la Máquina Virtual (Podman)
            "vm": {
                "hosts": [vm_ip]
            },
            "_meta": {
                "hostvars": {}
            }
        }
    except Exception as e:
        # En caso de error (ej: Terraform aún no aplicado o outputs vacíos) devolvemos vacío para evitar crashes
        inventory = {
            "all": {"hosts": []},
            "_meta": {"hostvars": {}}
        }
        
    print(json.dumps(inventory))

if __name__ == "__main__":
    main()
