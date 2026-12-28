import unittest

from secure.headers import PermissionsPolicy


class TestPermissionsPolicy(unittest.TestCase):
    def test_default_permissions_policy(self):
        """Test the default Permissions-Policy header."""
        policy = PermissionsPolicy()
        self.assertEqual(
            policy.header_value,
            "geolocation=(), microphone=(), camera=()",
        )

    def test_custom_permissions_policy(self):
        """Test setting custom directives in Permissions-Policy."""
        policy = PermissionsPolicy().camera("'self'").geolocation("'none'")
        self.assertEqual(policy.header_value, "camera=(self), geolocation=()")

    def test_clear_permissions_policy(self):
        """Test clearing all directives in Permissions-Policy."""
        policy = PermissionsPolicy().camera("'self'").clear()
        self.assertEqual(
            policy.header_value,
            "geolocation=(), microphone=(), camera=()",
        )

    def test_add_directive(self):
        """Test adding a specific directive to Permissions-Policy."""
        policy = PermissionsPolicy().add_directive("microphone", "'self'")
        self.assertIn("microphone=(self)", policy.header_value)

    def test_origin_quoting_normalization(self):
        """Origins with single, double, or no quotes normalize to double-quoted origins."""
        policy = PermissionsPolicy().geolocation(
            "'self'",
            "https://unquoted.example.com",
            "'https://single-quoted.example.com'",
            '"http://double-quoted.example.com"',
        )
        self.assertEqual(
            policy.header_value,
            'geolocation=(self "https://unquoted.example.com" "https://single-quoted.example.com" "http://double-quoted.example.com")',
        )

    def test_none_with_empty_tokens_ignored(self):
        """Empty/whitespace tokens do not trigger false combination errors with none/()."""
        policy = PermissionsPolicy().geolocation("", "none", "   ")
        self.assertEqual(policy.header_value, "geolocation=()")

    def test_none_with_other_tokens_raises(self):
        """none/() combined with non-empty tokens still raises ValueError."""
        with self.assertRaises(ValueError):
            PermissionsPolicy().geolocation("none", "self")
        with self.assertRaises(ValueError):
            PermissionsPolicy().geolocation("self", "()")


if __name__ == "__main__":
    unittest.main()
