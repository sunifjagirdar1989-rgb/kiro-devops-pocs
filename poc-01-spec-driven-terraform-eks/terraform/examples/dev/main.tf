module "network" {
  source             = "../../modules/network"
  project            = var.project
  environment        = var.environment
  single_nat_gateway = true
}

module "eks" {
  source                      = "../../modules/eks"
  project                     = var.project
  environment                 = var.environment
  private_subnet_ids          = module.network.private_subnet_ids
  cluster_public_access_cidrs = var.cluster_public_access_cidrs
}
