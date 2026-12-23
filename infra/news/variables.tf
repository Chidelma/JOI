variable "instance_type" {
  default = "t3.nano"
}
variable "docker_image_tag" {
  default = "latest"
}
variable "prefix" {
  type = string
}
variable "newsfeed_service_token" {
  type      = string
  sensitive = true
}
