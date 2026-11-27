import http.client
import os
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen

import pytest

BASE_URL = os.environ.get("BASE_URL")
DEFAULT_TIMEOUT = 2  # in secs


@pytest.mark.api
class TestApi(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(BASE_URL, "URL no configurada")
        self.assertTrue(len(BASE_URL) > 8, "URL no configurada")

    def get_status(self, url):
        # urlopen lanza HTTPError con los códigos 4xx/5xx
        try:
            return urlopen(url, timeout=DEFAULT_TIMEOUT).status
        except HTTPError as e:
            return e.code


    def test_api_add(self):
        url = f"{BASE_URL}/calc/add/4/2"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_add_fails(self):
        url = f"{BASE_URL}/calc/add/a/b"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )


    def test_api_substract(self):
        url = f"{BASE_URL}/calc/substract/4/2"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_substract_fails(self):
        url = f"{BASE_URL}/calc/substract/a/b"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )


    def test_api_multiply(self):
        url = f"{BASE_URL}/calc/multiply/4/2"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_multiply_fails(self):
        url = f"{BASE_URL}/calc/multiply/a/b"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )


    def test_api_divide(self):
        url = f"{BASE_URL}/calc/divide/4/2"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_divide_fails(self):
        url = f"{BASE_URL}/calc/divide/a/b"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )

    def test_api_divide_fails_divide_by_zero(self):
        url = f"{BASE_URL}/calc/divide/4/0"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )


    def test_api_power(self):
        url = f"{BASE_URL}/calc/power/4/2"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_power_fails(self):
        url = f"{BASE_URL}/calc/power/a/b"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )

    def test_api_power_fails_negative_base_non_integer_exponent(self):
        url = f"{BASE_URL}/calc/power/-4/0.5"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )

    
    def test_api_square_root(self):
        url = f"{BASE_URL}/calc/square_root/4"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_square_root_fails(self):
        url = f"{BASE_URL}/calc/square_root/a"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )

    def test_api_square_root_fails_negative_number(self):
        url = f"{BASE_URL}/calc/square_root/-4"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )


    def test_api_log_10(self):
        url = f"{BASE_URL}/calc/log_10/10"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.OK, f"Error en la petición API a {url}"
        )

    def test_api_log_10_fails(self):
        url = f"{BASE_URL}/calc/log_10/a"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )

    def test_api_log_10_fails_non_positive_number(self):
        url = f"{BASE_URL}/calc/log_10/0"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )

        url = f"{BASE_URL}/calc/log_10/-1"
        status = self.get_status(url)
        self.assertEqual(
            status, http.client.BAD_REQUEST, f"Error en la petición API a {url}"
        )
