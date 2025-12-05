import pytest

@pytest.mark.e2e
def test_homepage_loads(page, fastapi_server):
    """
    Test that the homepage loads correctly and shows the expected content.
    
    This test navigates to the homepage and verifies that the welcome message
    and authentication links are displayed correctly.
    """
    # Navigate to the test server (not hardcoded localhost)
    page.goto(fastapi_server)
    
    # Wait for the page to load
    page.wait_for_load_state('networkidle')
    
    # Check that the page title is correct (matches template block title)
    assert "Home" in page.title()
    
    # Check that the welcome message is displayed
    welcome_text = page.locator('h2:has-text("Welcome to the Calculations App")')
    assert welcome_text.is_visible()
    
    # Check that login/register instructions are shown
    instructions = page.locator('p:has-text("Please login or register")')
    assert instructions.is_visible()
