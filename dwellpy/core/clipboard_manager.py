"""Clipboard manager for HZ_Dwell application."""

import logging
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QClipboard
from pynput.keyboard import Controller, Key

logger = logging.getLogger(__name__)


class ClipboardManager:
    """Manages clipboard operations (copy, paste, cut)."""
    
    def __init__(self):
        """Initialize the clipboard manager."""
        self.keyboard = Controller()
        self.clipboard = QApplication.clipboard()
        logger.info("Clipboard manager initialized")
    
    def copy(self):
        """Simulate Ctrl+C to copy selected text."""
        try:
            logger.debug("Executing copy operation (Ctrl+C)")
            with self.keyboard.pressed(Key.ctrl):
                self.keyboard.press('c')
                self.keyboard.release('c')
            logger.info("Copy operation executed successfully")
            return True
        except Exception as e:
            logger.error(f"Copy operation failed: {e}")
            return False
    
    def paste(self):
        """Simulate Ctrl+V to paste clipboard content."""
        try:
            logger.debug("Executing paste operation (Ctrl+V)")
            with self.keyboard.pressed(Key.ctrl):
                self.keyboard.press('v')
                self.keyboard.release('v')
            logger.info("Paste operation executed successfully")
            return True
        except Exception as e:
            logger.error(f"Paste operation failed: {e}")
            return False
    
    def cut(self):
        """Simulate Ctrl+X to cut selected text."""
        try:
            logger.debug("Executing cut operation (Ctrl+X)")
            with self.keyboard.pressed(Key.ctrl):
                self.keyboard.press('x')
                self.keyboard.release('x')
            logger.info("Cut operation executed successfully")
            return True
        except Exception as e:
            logger.error(f"Cut operation failed: {e}")
            return False
    
    def get_clipboard_text(self):
        """Get current clipboard text content."""
        try:
            text = self.clipboard.text()
            logger.debug(f"Retrieved clipboard text (length: {len(text) if text else 0})")
            return text
        except Exception as e:
            logger.error(f"Failed to retrieve clipboard text: {e}")
            return ""
    
    def set_clipboard_text(self, text):
        """Set clipboard text content."""
        try:
            self.clipboard.setText(text)
            logger.debug(f"Set clipboard text (length: {len(text)})")
            return True
        except Exception as e:
            logger.error(f"Failed to set clipboard text: {e}")
            return False
    
    def clear_clipboard(self):
        """Clear clipboard content."""
        try:
            self.clipboard.clear()
            logger.info("Clipboard cleared")
            return True
        except Exception as e:
            logger.error(f"Failed to clear clipboard: {e}")
            return False
    
    def has_text(self):
        """Check if clipboard has text content."""
        try:
            return self.clipboard.mimeData().hasText()
        except Exception as e:
            logger.error(f"Failed to check clipboard content: {e}")
            return False
