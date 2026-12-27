import unittest

from network_formulas import (
    ipv4_subnet,
    required_ipv4_prefix,
    child_prefix_count,
    transfer_seconds,
    bandwidth_delay_product,
    window_throughput,
    link_utilization,
    packet_loss,
    required_instances,
    average_concurrency,
    downtime_allowance,
    daily_log_volume,
    full_mesh_links,
    nearest_rank_percentile,
)

class NetworkFormulaTests(unittest.TestCase):

    def test_ipv4_subnet(self):
        result = ipv4_subnet("192.168.10.75/26")

        self.assertEqual(
            result["network"],
            "192.168.10.64/26",
        )
        self.assertEqual(
            result["conventional_hosts"], 62
        )

    def test_prefix_sizing(self):
        self.assertEqual(required_ipv4_prefix(1), 30)
        self.assertEqual(required_ipv4_prefix(62), 26)
        self.assertEqual(required_ipv4_prefix(63), 25)
        self.assertEqual(required_ipv4_prefix(500), 23)

    def test_ipv6_prefix_count(self):
        self.assertEqual(
            child_prefix_count(48, 64, 128),
            65536,
        )

    def test_transfer_time(self):
        self.assertAlmostEqual(
            transfer_seconds(10e9, 100e6), 800
        )

    def test_bdp(self):
        self.assertAlmostEqual(
            bandwidth_delay_product(1e9, 80),
            10e6,
        )

    def test_window_throughput(self):
        self.assertAlmostEqual(
            window_throughput(256 * 1024, 50),
            41943040,
        )

    def test_utilization(self):
        self.assertAlmostEqual(
            link_utilization(6.8e9, 10e9), 68
        )

    def test_packet_loss(self):
        self.assertAlmostEqual(
            packet_loss(20000, 19940), 0.3
        )

    def test_instance_sizing(self):
        self.assertEqual(
            required_instances(12000, 3000), 7
        )

    def test_concurrency(self):
        self.assertAlmostEqual(
            average_concurrency(2000, 250), 500
        )

    def test_downtime(self):
        self.assertAlmostEqual(
            downtime_allowance(0.9999, 30),
            259.2,
        )

    def test_log_volume(self):
        self.assertEqual(
            daily_log_volume(10000, 480),
            414720000000,
        )

    def test_full_mesh(self):
        self.assertEqual(full_mesh_links(10), 45)

    def test_percentile(self):
        data = (
            [40] * 50
            + [75] * 40
            + [120] * 5
            + [600] * 4
            + [1800]
        )

        self.assertEqual(
            nearest_rank_percentile(data, 99),
            600,
        )

    def test_invalid_parameters(self):
        with self.assertRaises(ValueError):
            transfer_seconds(100, 0)

        with self.assertRaises(ValueError):
            required_ipv4_prefix(0)

if __name__ == "__main__":
    unittest.main()
