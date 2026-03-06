terraform {
  required_providers {
    # Proveedor oficial de Azure para manejar los recursos del cloud
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
    # Proveedor TLS usado para generar pares de llaves criptográficas (ej: llaves SSH)
    tls = {
      source  = "hashicorp/tls"
      version = "~> 4.0"
    }
    # Proveedor Local útil para escribir ficheros localmente tras su creación en Terraform
    local = {
      source  = "hashicorp/local"
      version = "~> 2.4"
    }
  }
}

provider "azurerm" {
  features {}
}
