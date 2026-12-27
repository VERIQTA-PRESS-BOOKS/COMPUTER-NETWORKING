import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import boto3
from botocore.stub import Stubber

import audit_default_routes


class RouteAuditTests(unittest.TestCase):
    def setUp(self):
        self.client = boto3.client(
            "ec2",
            region_name="us-east-1",
            aws_access_key_id="offline-test",
            aws_secret_access_key="offline-test",
        )
        self.stub = Stubber(self.client)
        self.stub.activate()
        self.addCleanup(self.stub.deactivate)
        factory = patch.object(audit_default_routes.boto3, "client", return_value=self.client)
        factory.start()
        self.addCleanup(factory.stop)

    def test_paginated_active_blackhole_and_missing_default_routes(self):
        self.stub.add_response(
            "describe_route_tables",
            {
                "RouteTables": [
                    {"RouteTableId": "rtb-1", "VpcId": "vpc-1", "Routes": [
                        {"DestinationCidrBlock": "0.0.0.0/0", "GatewayId": "igw-1", "State": "active"},
                    ]},
                    {"RouteTableId": "rtb-2", "VpcId": "vpc-1", "Routes": [
                        {"DestinationIpv6CidrBlock": "::/0", "GatewayId": "igw-1", "State": "active"},
                    ]},
                ],
                "NextToken": "next-page",
            },
            {},
        )
        self.stub.add_response(
            "describe_route_tables",
            {"RouteTables": [{"RouteTableId": "rtb-3", "VpcId": "vpc-2", "Routes": [
                {"DestinationCidrBlock": "0.0.0.0/0", "NatGatewayId": "nat-1", "State": "blackhole"},
            ]}]},
            {"NextToken": "next-page"},
        )
        output = io.StringIO()
        with redirect_stdout(output):
            audit_default_routes.audit_routes("us-east-1")
        self.assertEqual(output.getvalue().splitlines(), [
            "INFO vpc-1 rtb-1 destination=0.0.0.0/0 target=GatewayId=igw-1 state=active",
            "INFO vpc-1 rtb-2 no IPv4 default route",
            "WARN vpc-2 rtb-3 destination=0.0.0.0/0 target=NatGatewayId=nat-1 state=blackhole",
        ])
        self.stub.assert_no_pending_responses()

    def test_access_denied_is_reported(self):
        self.stub.add_client_error(
            "describe_route_tables",
            service_error_code="UnauthorizedOperation",
            expected_params={},
        )
        error = io.StringIO()
        with patch("sys.argv", ["audit_default_routes.py", "--region", "us-east-1"]):
            with redirect_stderr(error):
                self.assertEqual(audit_default_routes.main(), 1)
        self.assertIn("UnauthorizedOperation", error.getvalue())
        self.stub.assert_no_pending_responses()


if __name__ == "__main__":
    unittest.main()
