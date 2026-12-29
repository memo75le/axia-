# AXIA — variables Terraform (système 08 · Infrastructure)
# Statut : SCAFFOLD_ONLY. Aucune ressource provisionnée. [À FOURNIR] : cloud cible, région, noms.
variable "environment" {
  description = "Environnement cible (dev, staging, prod) — [À FOURNIR]"
  type        = string
  default     = "dev"
}

variable "project_name" {
  description = "Nom du projet AXIA — [À FOURNIR]"
  type        = string
  default     = "axia"
}
