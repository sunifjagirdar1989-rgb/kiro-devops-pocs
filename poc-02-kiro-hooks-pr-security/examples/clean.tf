resource "aws_security_group" "app" {
  description = "App tier; ingress only from the ALB security group"
  ingress {
    from_port       = 8080
    to_port         = 8080
    protocol        = "tcp"
    security_groups = [aws_security_group.alb.id]
  }
}
# TODO(#123): add VPC endpoint for ECR
