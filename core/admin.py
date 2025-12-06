from django.contrib import admin
from django.utils.html import format_html

# Custom CSS for Dark/Cyberpunk Theme
# We inject this via the site_header which is rendered in the base template.
custom_style = """
<style>
    :root {
        --primary-color: #6200ea;
        --secondary-color: #03dac6;
        --bg-color: #121212;
        --surface-color: #1e1e1e;
        --text-color: #ffffff;
        --text-secondary: #b0bec5;
        --header-bg: #212121;
        --link-color: #82b1ff;
    }

    body {
        background-color: var(--bg-color) !important;
        color: var(--text-color) !important;
        font-family: 'Roboto', sans-serif;
    }

    /* Header */
    #header {
        background: var(--header-bg) !important;
        border-bottom: 2px solid var(--primary-color);
    }
    
    #header a.branding {
        color: var(--secondary-color) !important;
        font-weight: bold;
        font-size: 1.2rem;
    }
    
    #user-tools {
        color: var(--text-secondary);
    }

    /* Breadcrumbs */
    div.breadcrumbs {
        background: var(--surface-color) !important;
        color: var(--text-secondary) !important;
    }
    
    div.breadcrumbs a {
        color: var(--link-color) !important;
    }

    /* Dashboard & Content */
    #content {
        background: var(--bg-color) !important;
    }

    .module caption, .inline-group h2 {
        background: var(--primary-color) !important;
        color: white !important;
    }
    
    .module {
        background: var(--surface-color) !important;
        border: none !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    .module table {
        color: var(--text-color);
    }
    
    /* Links */
    a:link, a:visited {
        color: var(--link-color) !important;
    }
    
    /* Buttons */
    .button, input[type=submit], input[type=button], .submit-row input, a.button {
        background: var(--primary-color) !important;
        color: white !important;
        border: none;
        border-radius: 4px;
        transition: opacity 0.3s;
    }
    
    .button:hover, input[type=submit]:hover, input[type=button]:hover {
        opacity: 0.8;
    }
    
    .button.default, input[type=submit].default, .submit-row input.default {
        background: var(--secondary-color) !important;
        color: black !important;
    }

    /* Forms */
    .form-row {
        border-bottom: 1px solid #333 !important;
    }
    
    label {
        color: var(--text-secondary) !important;
    }
    
    input, select, textarea {
        background: #2c2c2c !important;
        color: white !important;
        border: 1px solid #444 !important;
        border-radius: 3px;
    }

    /* Login Page specifics */
    .login #header {
        background: var(--header-bg) !important;
    }
    
    .login .submit-row input {
        background: var(--primary-color) !important;
    }
</style>
"""

# Custom Icon (using emoji for simplicity as requested 'different icon')
custom_icon = "⚡"

from django.utils.safestring import mark_safe

# Combining Icon, Title, and CSS
# Note: Use mark_safe for the CSS content so it isn't escaped by format_html
admin.site.site_header = format_html("{} Nebula Admin {}", custom_icon, mark_safe(custom_style))
admin.site.site_title = "Nebula Admin"
admin.site.index_title = "Control Center"

# Register your models here.
