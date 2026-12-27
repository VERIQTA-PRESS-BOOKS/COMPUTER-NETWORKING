# Chapter 13. Cloud Networking and Hybrid Infrastructure

Check CIDR overlaps and audit AWS route tables.

[All chapters](../../README.md#chapter-guide)

## Try it

The CIDR check works offline. The route audit uses boto3 and AWS credentials with permission to describe route tables. Terraform files are for the dedicated lab account in Chapter 13. Review the plan and clean up lab resources using the book’s teardown steps.

```bash
python3 validate_cloud_cidrs.py cidrs.json
```

## Files

- [audit_default_routes.py](audit_default_routes.py)
- [cidrs.json](cidrs.json)
- [main.tf](main.tf)
- [outputs.tf](outputs.tf)
- [requirements.txt](requirements.txt)
- [validate_cloud_cidrs.py](validate_cloud_cidrs.py)
- [variables.tf](variables.tf)
- [versions.tf](versions.tf)
