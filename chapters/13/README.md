# Chapter 13. Cloud Networking and Hybrid Infrastructure

Check CIDR overlaps and audit AWS route tables.

[All chapters](../../README.md#chapter-guide)

## Try it

The CIDR check works offline. The route audit uses boto3 and AWS credentials with permission to describe route tables. Terraform files are for the dedicated lab account in Chapter 13. Review the plan and clean up lab resources using the book’s teardown steps.

```bash
python3 validate_cloud_cidrs.py cidrs.json
```

## AWS and Terraform

Install the AWS audit dependency in a virtual environment. Use a lab AWS identity with permission to describe route tables, and select the region you want to inspect.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python audit_default_routes.py --region us-east-1
```

Run Terraform from this chapter folder. Choose an availability zone in the configured region. Chapter 13 walks through reviewing the plan, optional deployment, and teardown.

```bash
terraform init
terraform fmt -check
terraform validate
terraform plan -var="availability_zone=us-east-1a" -out=network.tfplan
```

## Verify without an AWS account

Install the AWS audit dependency in the virtual environment as shown above.
The SDK test supplies local responses for route-table pagination, active and
blackhole routes, missing IPv4 defaults, and denied access. The Terraform test
uses a mock provider. It requires Terraform 1.7 or later and access to the
provider registry during initialization. These checks require no AWS
credentials and create no cloud resources.

```bash
python -m unittest -v test_audit_default_routes.py
terraform init -backend=false
terraform test
```

## Files

- [audit_default_routes.py](audit_default_routes.py)
- [cidrs.json](cidrs.json)
- [main.tf](main.tf)
- [outputs.tf](outputs.tf)
- [requirements.txt](requirements.txt)
- [validate_cloud_cidrs.py](validate_cloud_cidrs.py)
- [test_audit_default_routes.py](test_audit_default_routes.py)
- [Terraform mock test](tests/network.tftest.hcl)
- [variables.tf](variables.tf)
- [versions.tf](versions.tf)
