# SentinelCloud is a lightweight cloud security posture scanner designed to identify common cloud misconfigurations and provide prioritized remediation recommendations

## Problem Statement

Cloud environments can contain security risks such as publicly exposed storage, missing encryption, weak identity controls,open network port and disabled audit logging

SentinelCloud helps security teams identify these risks through automation checks and generates actionable findings

## Planned security checks

- Public S3 bucket detection
- S3 encryption validation
- IAM Users without MFA
- Old IAM access keys
- Public SSH and RDP exposure
- CloudTrail logging status
- Unencrypted storage volumes


## Tech Stack
- Python
- JSON
- Git and Github
- AWS SDK for Python(Boto3) - planned
- Docker - planned
- FastAPI - planned


# Project Status
Under Development

## Disclaimer
This project uses mock cloud resource data during initial development.No commercial data is used.