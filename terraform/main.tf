resource "aws_instance" "devsecops_server" {
  ami           = "ami-07a00cf47dbbc844c"
  instance_type = "t3.micro"

  tags = {
    Name = "devsecops-server"
  }
}
