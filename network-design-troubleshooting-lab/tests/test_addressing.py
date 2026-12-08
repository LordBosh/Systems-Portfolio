import ipaddress
import unittest


NETWORKS = [
    ipaddress.ip_network("10.20.10.0/24"),
    ipaddress.ip_network("10.20.20.0/24"),
    ipaddress.ip_network("10.20.30.0/24"),
    ipaddress.ip_network("10.20.40.0/24"),
    ipaddress.ip_network("10.20.99.0/24"),
]


class AddressingPlanTests(unittest.TestCase):
    def test_subnets_do_not_overlap(self):
        for index, network in enumerate(NETWORKS):
            for other in NETWORKS[index + 1 :]:
                self.assertFalse(network.overlaps(other), f"{network} overlaps {other}")

    def test_gateways_are_usable(self):
        for network in NETWORKS:
            self.assertIn(network.network_address + 1, network.hosts())


if __name__ == "__main__":
    unittest.main()

