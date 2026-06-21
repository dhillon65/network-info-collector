import unittest

from collector.system_info import get_system_info


class TestSystemInfo(unittest.TestCase):

    def test_system_info_returns_dictionary(self):
        result = get_system_info()

        self.assertIsInstance(result, dict)

    def test_required_keys_exist(self):
        result = get_system_info()

        self.assertIn("hostname", result)
        self.assertIn("os", result)
        self.assertIn("os_version", result)
        self.assertIn("architecture", result)


if __name__ == "__main__":
    unittest.main()