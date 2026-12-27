mock_provider "aws" {}

run "chapter_13_network" {
  command = plan

  variables {
    availability_zone = "us-east-1a"
  }

  assert {
    condition     = aws_subnet.application.cidr_block == "10.10.10.0/24" && !aws_subnet.application.map_public_ip_on_launch
    error_message = "The application subnet must use the chapter CIDR and disable public address assignment."
  }

  assert {
    condition     = length(aws_route_table.public.route) == 1
    error_message = "The public route table must contain the internet gateway route."
  }
}
