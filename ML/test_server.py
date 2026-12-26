"""Input checks of the prediction API. They need no model file."""
import unittest

import server


class InvalidInputTest(unittest.TestCase):
    """Bad input is the caller's error, so it returns 400 and never 500."""

    def setUp(self) -> None:
        self.client = server.app.test_client()

    def test_predict_url_rejects_bad_input(self) -> None:
        for body in ("x", "[]", '"text"', "null", "{}", '{"url": 5}', '{"url": ""}'):
            with self.subTest(body=body):
                res = self.client.post("/predict_url", data=body, content_type="application/json")
                self.assertEqual(res.status_code, 400)
        res = self.client.post("/predict_url", data="x", content_type="text/plain")
        self.assertEqual(res.status_code, 400)

    def test_predict_batch_rejects_bad_input(self) -> None:
        for body in ("x", "[]", "null", "{}", '{"urls": "text"}'):
            with self.subTest(body=body):
                res = self.client.post("/predict_batch", data=body, content_type="application/json")
                self.assertEqual(res.status_code, 400)


if __name__ == "__main__":
    unittest.main()
