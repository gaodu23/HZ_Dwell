"""Configuration module for Dwellpy."""

from .constants import (
    APP_NAME,
    Colors,
    BUTTON_STYLES,
    DEFAULT_SETTINGS,
    CLICK_MODES,
    BUTTON_IDS
)
from .languages import (
    LANGUAGES,
    TRANSLATIONS,
    get_text,
    get_current_language
)

__all__ = [
    'APP_NAME',
    'Colors', 
    'BUTTON_STYLES',
    'DEFAULT_SETTINGS',
    'CLICK_MODES',
    'BUTTON_IDS',
    'LANGUAGES',
    'TRANSLATIONS',
    'get_text',
    'get_current_language'
]
