import unittest

from collector.network_info import get_network_info


class TestNetworkInfo(unittest.TestCase):

    def test_network_info_returns_dictionary(self):
        result = get_network_info()

        self.assertIsInstance(result, dict)

    def test_required_keys_exist(self):
        result = get_network_info()

        self.assertIn("local_ip", result)
        self.assertIn("mac_address", result)
        self.assertIn("interfaces", result)


if __name__ == "__main__":
    unittest.main()