variable "access_key" {
  type    = string
}

variable "secret_key" {
  type    = string
}

variable "region" {
  type    = string
  default = "us-east-1" # pick a region where your Bedrock model is available
}

# In the Terraform below, model_id is passed as a variable so you can plug in an active model ID available in your AWS Region.
variable "model_id" {
  type    = string
  default = "meta.llama3-8b-instruct-v1:0" # Llama 3 on Bedrock (Ollama is not a Bedrock model)
}

variable "name" {
  type    = string
  default = "bedrock-search"
}