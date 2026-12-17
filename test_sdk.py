import json
import unittest
from unittest.mock import patch
from findemailapi import FindEmailAPI


class ClientTest(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_requests(self, send):
        send.return_value.__enter__.return_value.read.return_value = b'{"code":"ok","data":{}}'
        api = FindEmailAPI("fixture")
        api.disposable("example.org")
        self.assertFalse(send.call_args.args[0].has_header("Authorization"))
        api.bulk_verify(["a@example.org"])
        req = send.call_args.args[0]
        self.assertEqual(req.get_header("Authorization"), "Bearer fixture")
        self.assertEqual(json.loads(req.data), {"emails": ["a@example.org"]})
