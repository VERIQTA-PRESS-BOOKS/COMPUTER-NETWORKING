output "vpc_id" {
  value = aws_vpc.main.id
}

output "public_subnet_id" {
  value = aws_subnet.public.id
}

output "application_subnet_id" {
  value = aws_subnet.application.id
}

output "application_security_group_id" {
  value = aws_security_group.application.id
}
