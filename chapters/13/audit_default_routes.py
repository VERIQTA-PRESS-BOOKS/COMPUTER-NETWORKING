import argparse
import sys

import boto3
from botocore.exceptions import (
    BotoCoreError,
    ClientError,
)


TARGET_FIELDS = (
    "GatewayId",
    "NatGatewayId",
    "TransitGatewayId",
    "VpcPeeringConnectionId",
    "NetworkInterfaceId",
    "InstanceId",
    "VpcEndpointId",
    "LocalGatewayId",
    "CarrierGatewayId",
    "CoreNetworkArn",
)


def get_target(route):
    for field in TARGET_FIELDS:
        if route.get(field):
            return f"{field}={route[field]}"

    return "unknown"


def audit_routes(region):
    ec2 = boto3.client("ec2", region_name=region)

    paginator = ec2.get_paginator(
        "describe_route_tables"
    )

    for page in paginator.paginate():
        for table in page["RouteTables"]:
            table_id = table["RouteTableId"]
            vpc_id = table["VpcId"]

            defaults = [
                route
                for route in table.get("Routes", [])
                if route.get("DestinationCidrBlock")
                == "0.0.0.0/0"
            ]

            if not defaults:
                print(
                    f"INFO {vpc_id} {table_id} "
                    "no IPv4 default route"
                )
                continue

            for route in defaults:
                state = route.get("State", "unknown")
                target = get_target(route)

                severity = (
                    "WARN"
                    if state != "active"
                    else "INFO"
                )

                print(
                    f"{severity} {vpc_id} {table_id} "
                    f"destination=0.0.0.0/0 "
                    f"target={target} state={state}"
                )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--region", required=True)
    args = parser.parse_args()

    try:
        audit_routes(args.region)
    except (BotoCoreError, ClientError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
