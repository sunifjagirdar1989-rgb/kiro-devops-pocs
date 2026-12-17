# Intentionally risky sample for the guardrail demo. Do not deploy.
resource "aws_security_group" "bad" {
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # ingress open to the world
  }
}
# TODO: tighten this later
