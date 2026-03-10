"""Caesar Cipher Engine - Core encryption/decryption logic"""

import hashlib
import random
import math
from typing import Tuple, List, Dict


class CaesarCipher:
    """Caesar Cipher implementation with support for various character sets"""
    
    UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    LOWERCASE = "abcdefghijklmnopqrstuvwxyz"
    DIGITS = "0123456789"
    ALPHANUMERIC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    ASCII_PRINTABLE = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    
    def __init__(self, charset: str = None):
        """Initialize Caesar cipher with a character set."""
        self.charset = charset or self.UPPERCASE
        self.charset_size = len(self.charset)
        
    def encrypt(self, plaintext: str, shift: int) -> str:
        """Encrypt plaintext using Caesar cipher."""
        shift = shift % self.charset_size
        ciphertext = ""
        
        for char in plaintext:
            if char in self.charset:
                # Character is directly in charset
                index = self.charset.index(char)
                new_index = (index + shift) % self.charset_size
                new_char = self.charset[new_index]
                ciphertext += new_char
            elif char.upper() in self.charset:
                # Try uppercase version (for mixed-case charsets)
                index = self.charset.index(char.upper())
                new_index = (index + shift) % self.charset_size
                new_char = self.charset[new_index]
                ciphertext += new_char if char.isupper() else new_char.lower()
            elif char.lower() in self.charset:
                # Try lowercase version (for mixed-case charsets)
                index = self.charset.index(char.lower())
                new_index = (index + shift) % self.charset_size
                new_char = self.charset[new_index]
                ciphertext += new_char if char.islower() else new_char.upper()
            else:
                # Character not in charset, keep as is
                ciphertext += char
        
        return ciphertext
    
    def decrypt(self, ciphertext: str, shift: int) -> str:
        """Decrypt ciphertext using Caesar cipher."""
        return self.encrypt(ciphertext, -shift)
    
    def multi_round_encrypt(self, plaintext: str, shifts: List[int]) -> str:
        """Apply Caesar cipher multiple times with different shifts."""
        result = plaintext
        for shift in shifts:
            result = self.encrypt(result, shift)
        return result
    
    def multi_round_decrypt(self, ciphertext: str, shifts: List[int]) -> str:
        """Decrypt multi-round encrypted text."""
        result = ciphertext
        for shift in reversed(shifts):
            result = self.decrypt(result, shift)
        return result
    
    def password_to_key(self, password: str) -> int:
        """Convert password to numeric key using SHA256."""
        hash_obj = hashlib.sha256(password.encode())
        hash_value = int(hash_obj.hexdigest(), 16)
        return hash_value % self.charset_size
    
    def generate_random_shift(self) -> int:
        """Generate random shift value suitable for the charset."""
        return random.randint(1, self.charset_size - 1)
    
    @staticmethod
    def calculate_entropy(text: str) -> float:
        """Calculate Shannon entropy of the text."""
        if not text:
            return 0.0
        
        frequencies = {}
        for char in text:
            frequencies[char] = frequencies.get(char, 0) + 1
        
        entropy = 0.0
        text_length = len(text)
        
        for count in frequencies.values():
            probability = count / text_length
            entropy -= probability * math.log2(probability)
        
        return entropy
    
    def get_frequency_distribution(self, text: str) -> Dict[str, float]:
        """Get character frequency distribution for text."""
        if not text:
            return {}
        
        frequencies = {}
        for char in text:
            if char in self.charset:
                # Character is directly in charset
                frequencies[char] = frequencies.get(char, 0) + 1
            elif char.upper() in self.charset:
                # Try uppercase version
                frequencies[char.upper()] = frequencies.get(char.upper(), 0) + 1
            elif char.lower() in self.charset:
                # Try lowercase version
                frequencies[char.lower()] = frequencies.get(char.lower(), 0) + 1
        
        text_length = sum(frequencies.values())
        if text_length == 0:
            return {}
            
        for char in frequencies:
            frequencies[char] /= text_length
        
        return frequencies
