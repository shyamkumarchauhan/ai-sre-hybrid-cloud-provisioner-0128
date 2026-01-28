provider "aws" {
  region = var.region
}

variable "region" {}
variable "count" {
  default = 1
}

resource "aws_instance" "app" {
  count = var.count
  ami = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.micro"
}

