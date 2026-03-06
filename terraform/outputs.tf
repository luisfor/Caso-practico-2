# ==========================================
# Salidas Generales de Azure
# ==========================================
output "resource_group_name" {
  value = azurerm_resource_group.rg.name
}

# ==========================================
# Salidas del Container Registry (ACR)
# ==========================================
output "acr_login_server" {
  value = azurerm_container_registry.acr.login_server
}

output "acr_admin_username" {
  value = azurerm_container_registry.acr.admin_username
  sensitive = true
}

output "acr_admin_password" {
  value = azurerm_container_registry.acr.admin_password
  sensitive = true
}

# ==========================================
# Información de la Máquina Virtual
# ==========================================
data "azurerm_public_ip" "pip" {
  name                = azurerm_public_ip.pip.name
  resource_group_name = azurerm_linux_virtual_machine.vm.resource_group_name
}

output "vm_public_ip" {
  value = data.azurerm_public_ip.pip.ip_address
}

# ==========================================
# Información del Cluster de Kubernetes (AKS)
# ==========================================
output "aks_cluster_name" {
  value = azurerm_kubernetes_cluster.aks.name
}

output "kube_config" {
  value = azurerm_kubernetes_cluster.aks.kube_config_raw
  sensitive = true
}
