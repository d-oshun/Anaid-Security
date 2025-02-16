#unit tests
import unittest
from unittest.mock import patch, MagicMock
from anaid.utils import *


class TestGetAppID(unittest.TestCase):

    @patch('anaid.utils.requests.get')  # Mocking requests.get to simulate real requests.
    def test_valid_app_id(self, mock_get):
        """Test if the function extracts the correct App ID from a valid Instagram page."""
        mock_html = '''
        <html><head><meta name="apple:content_id" content="389801252"></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the request response

        result = get_appid("https://apps.apple.com/us/app/instagram/id389801252")
        self.assertEqual(result, "389801252")  # Assert that the correct app ID is returned

    @patch('anaid.utils.requests.get')
    def test_missing_meta_tag(self, mock_get):
        """Test if the function returns None when the meta tag is missing."""
        mock_html = '''
        <html><head><title>No App ID Here</title></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the request response

        result = get_appid("https://example.com/no-app-id")
        self.assertIsNone(result)  # Expect None if the meta tag is missing


    @patch('anaid.utils.requests.get')
    def test_empty_html(self, mock_get):
        """Test if the function handles empty HTML content."""
        mock_html = ''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response

        result = get_appid("https://example.com/empty")
        self.assertIsNone(result)  # Expect None when HTML content is empty

    @patch('anaid.utils.requests.get')
    def test_malformed_html(self, mock_get):
        """Test if the function handles malformed HTML (e.g., missing closing tags)."""
        mock_html = '<html><head><meta name="apple:content_id" content="389801252"></head>'  # Malformed HTML (missing closing </html>)
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response

        result = get_appid("https://example.com/malformed")
        self.assertEqual(result, "389801252")  # Expect the app ID to still be extracted

    @patch('anaid.utils.requests.get')
    def test_valid_url_with_no_content(self, mock_get):
        """Test if the function returns None when no content is provided in the meta tag."""
        mock_html = '''
        <html><head><meta name="apple:content_id"></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response

        result = get_appid("https://example.com/no-content-meta")
        self.assertIsNone(result)  # Expect None if content attribute is missing in meta tag

    @patch('anaid.utils.requests.get')
    def test_valid_url_with_different_domain(self, mock_get):
        """Test if the function works for a URL from a different domain."""
        mock_html = '''
        <html><head><meta name="apple:content_id" content="567890123"></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response

        result = get_appid("https://apps.example.com/someapp/id567890123")
        self.assertEqual(result, "567890123")  # Expect correct app ID from a different domain

    @patch('anaid.utils.requests.get')
    def test_performance_large_page(self, mock_get):
        """Test if the function handles large HTML content gracefully."""
        mock_html = '<html><head><meta name="apple:content_id" content="123456789"></head>' + ' ' * 10**6 + '</html>'
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response

        result = get_appid("https://example.com/large-page")
        self.assertEqual(result, "123456789")  # Ensure that app ID is correctly extracted even from a large page


class TestGetAppName(unittest.TestCase):

    @patch('anaid.utils.requests.get')  # Mocking requests.get to simulate real requests.
    def test_valid_app_name(self, mock_get):
        """Test if the function extracts the app name correctly from the page."""
        mock_html = '''
        <html><head><h1 class="product-header__title"><span class="badge">12+</span> Instagram</h1></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the request response

        result = get_app_name("https://apps.apple.com/us/app/instagram/id389801252")
        self.assertEqual(result, "Instagram")  # Assert that the correct app name is returned

    @patch('anaid.utils.requests.get')
    def test_missing_app_name_tag(self, mock_get):
        """Test if the function returns None when the app name tag is missing."""
        mock_html = '''
        <html><head><title>No App Name Here</title></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the request response

        result = get_app_name("https://example.com/no-app-name")
        self.assertIsNone(result)  # Expect None if the app name tag is missing

    @patch('anaid.utils.requests.get')
    def test_missing_age_rating(self, mock_get):
        """Test if the function works correctly even when the age rating is missing."""
        mock_html = '''
        <html><head><h1 class="product-header__title">Instagram</h1></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the request response

        result = get_app_name("https://apps.apple.com/us/app/instagram/id389801252")
        self.assertEqual(result, "Instagram")  # Assert that the app name is still extracted correctly even without an age rating

    @patch('anaid.utils.requests.get')
    def test_edge_case_empty_html(self, mock_get):
        """Test if the function handles empty HTML content."""
        mock_html = ''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the request response

        result = get_app_name("https://example.com/empty")
        self.assertIsNone(result)  # Expect None when HTML content is empty


class TestGetCat(unittest.TestCase):

    @patch('anaid.utils.requests.get')  # Mocking requests.get to simulate the HTTP request
    def test_valid_category(self, mock_get):
        """Test if the function correctly extracts the app category."""
        mock_html = '''
        <html><head><div class="information-list__item"><dt class="information-list__item__term">Category</dt>
        <dd class="information-list__item__definition"><a class="link">Photo & Video</a></dd></div></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the HTTP response

        result = get_cat("https://apps.apple.com/us/app/instagram/id389801252")
        self.assertEqual(result, "Photo & Video")  # Assert the correct category is returned

    @patch('anaid.utils.requests.get')
    def test_missing_category(self, mock_get):
        """Test if the function returns 'Unknown Category' when the 'Category' information is missing."""
        mock_html = '''
        <html><head><div class="information-list__item"><dt class="information-list__item__term">Not Category</dt>
        <dd class="information-list__item__definition"><a class="link">Entertainment</a></dd></div></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the HTTP response

        result = get_cat("https://apps.apple.com/us/app/entertainment-app/id123456789")
        self.assertEqual(result, "Unknown Category")  # Expect the default category if no "Category" is found

    @patch('anaid.utils.requests.get')
    def test_multiple_category_entries(self, mock_get):
        """Test if the function handles multiple 'Category' entries correctly (it should pick the first one)."""
        mock_html = '''
        <html><head><div class="information-list__item"><dt class="information-list__item__term">Category</dt>
        <dd class="information-list__item__definition"><a class="link">Lifestyle</a></dd></div>
        <div class="information-list__item"><dt class="information-list__item__term">Category</dt>
        <dd class="information-list__item__definition"><a class="link">Health</a></dd></div></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the HTTP response

        result = get_cat("https://apps.apple.com/us/app/multi-category-app/id987654321")
        self.assertEqual(result, "Lifestyle")  # Ensure the first category is returned

    @patch('anaid.utils.requests.get')
    def test_no_category_in_info(self, mock_get):
        """Test if the function returns 'Unknown Category' when no 'Category' term is found in the info items."""
        mock_html = '''
        <html><head><div class="information-list__item"><dt class="information-list__item__term">Developer</dt>
        <dd class="information-list__item__definition"><a class="link">Some Developer</a></dd></div></head></html>
        '''
        mock_response = MagicMock()
        mock_response.content = mock_html
        mock_get.return_value = mock_response  # Mock the HTTP response

        result = get_cat("https://apps.apple.com/us/app/no-category-app/id543210987")
        self.assertEqual(result, "Unknown Category")  # Expect 'Unknown Category' when no category is present


if __name__ == '__main__':
    unittest.main()
