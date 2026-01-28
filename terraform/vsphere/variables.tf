variable "vsphere_server" {
  description = "vSphere server address"
  type        = string
}

variable "user" {
  description = "vSphere user"
  type        = string
}

variable "password" {
  description = "vSphere password"
  type        = string
}

variable "count" {
  description = "Number of VMs to create"
  type        = number
  default     = 1
}

