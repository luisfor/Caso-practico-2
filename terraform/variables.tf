variable "location" {
  description = "Localización de los recursos en Azure"
  type        = string
  default     = "northeurope"
}

variable "resource_group_name" {
  description = "Nombre del grupo de recursos principal"
  type        = string
  default     = "cp2-rg-luis"
}

variable "acr_name" {
  description = "Nombre único del Azure Container Registry"
  type        = string
  default     = "acrpodmanaks2026casopractico2"
}

variable "vm_admin_username" {
  description = "Usuario administrador de la máquina virtual"
  type        = string
  default     = "azureuser"
}

variable "aks_cluster_name" {
  description = "Nombre del cluster de AKS"
  type        = string
  default     = "cp2-aks-cluster"
}
