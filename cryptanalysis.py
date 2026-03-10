"""
Cryptanalysis Tools for Caesar Cipher
Implements brute force attacks and frequency analysis
"""

import math
from typing import Dict, List, Tuple
from cipher_engine import CaesarCipher


# English language character frequencies (based on large corpus)
ENGLISH_FREQUENCIES = {
    'E': 0.1270, 'T': 0.0905, 'A': 0.0817, 'O': 0.0751, 'I': 0.0697,
    'N': 0.0674, 'S': 0.0633, 'H': 0.0609, 'R': 0.0599, 'D': 0.0425,
    'L': 0.0403, 'C': 0.0278, 'U': 0.0276, 'M': 0.0241, 'W': 0.0236,
    'F': 0.0223, 'G': 0.0202, 'Y': 0.0197, 'P': 0.0193, 'B': 0.0149,
    'V': 0.0098, 'K': 0.0077, 'J': 0.0015, 'X': 0.0015, 'Q': 0.0010,
    'Z': 0.0007, ' ': 0.1250
}


class BruteForce:
    """
    Brute force attack on Caesar cipher.
    Tries all possible shifts and scores results.
    """
    
    def __init__(self, cipher: CaesarCipher = None):
        """
        Initialize brute force analyzer.
        
        Args:
            cipher: CaesarCipher instance. Creates default if None.
        """
        self.cipher = cipher or CaesarCipher()
    
    def attack(self, ciphertext: str) -> List[Tuple[int, str]]:
        """
        Perform brute force attack on ciphertext.
        Returns all possible decryptions.
        
        Args:
            ciphertext: Encrypted text
            
        Returns:
            List of (shift, plaintext) tuples for all shifts
        """
        results = []
        charset_size = self.cipher.charset_size
        
        for shift in range(charset_size):
            plaintext = self.cipher.decrypt(ciphertext, shift)
            results.append((shift, plaintext))
        
        return results
    
    def attack_with_scoring(self, ciphertext: str) -> List[Tuple[int, str, float]]:
        """
        Perform brute force attack and score results using frequency analysis.
        
        Args:
            ciphertext: Encrypted text
            
        Returns:
            List of (shift, plaintext, score) tuples sorted by score (high to low)
        """
        results = self.attack(ciphertext)
        scored_results = []
        
        for shift, plaintext in results:
            score = self._score_plaintext(plaintext)
            scored_results.append((shift, plaintext, score))
        
        # Sort by score (descending)
        scored_results.sort(key=lambda x: x[2], reverse=True)
        return scored_results
    
    def _score_plaintext(self, text: str) -> float:
        """
        Score plaintext based on English frequency analysis.
        Higher score = more likely to be correct English text.
        
        Args:
            text: Text to score
            
        Returns:
            Score value
        """
        # Calculate chi-squared test statistic
        text_upper = text.upper()
        frequencies = self.cipher.get_frequency_distribution(text_upper)
        
        chi_squared = 0.0
        charset_size = self.cipher.charset_size
        
        for char in self.cipher.charset:
            expected_freq = ENGLISH_FREQUENCIES.get(char, 0.01 / charset_size)
            observed_freq = frequencies.get(char, 0)
            
            if expected_freq > 0:
                chi_squared += ((observed_freq - expected_freq) ** 2) / expected_freq
        
        # Lower chi-squared = better match. Convert to score (higher is better)
        return 1.0 / (1.0 + chi_squared)


class FrequencyAnalysis:
    """
    Frequency analysis tools for cryptanalysis.
    Analyzes character distributions and performs chi-squared tests.
    """
    
    def __init__(self, cipher: CaesarCipher = None):
        """
        Initialize frequency analyzer.
        
        Args:
            cipher: CaesarCipher instance. Creates default if None.
        """
        self.cipher = cipher or CaesarCipher()
    
    def analyze(self, text: str) -> Dict[str, float]:
        """
        Analyze character frequency distribution of text.
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary with character->frequency (0-1) mapping
        """
        return self.cipher.get_frequency_distribution(text)
    
    def chi_squared_test(self, text: str, expected_freq: Dict[str, float] = None) -> float:
        """
        Perform chi-squared test on text against expected distribution.
        
        Args:
            text: Text to analyze
            expected_freq: Expected frequency distribution. Uses English if None.
            
        Returns:
            Chi-squared test statistic (lower = better match)
        """
        if expected_freq is None:
            expected_freq = ENGLISH_FREQUENCIES
        
        observed_freq = self.analyze(text.upper())
        chi_squared = 0.0
        charset_size = self.cipher.charset_size
        
        for char in self.cipher.charset:
            exp = expected_freq.get(char, 0.01 / charset_size)
            obs = observed_freq.get(char, 0)
            
            if exp > 0:
                chi_squared += ((obs - exp) ** 2) / exp
        
        return chi_squared
    
    def get_probable_shifts(self, ciphertext: str, top_n: int = 5) -> List[Tuple[int, str, float]]:
        """
        Get the most probable shifts for a ciphertext.
        
        Args:
            ciphertext: Encrypted text
            top_n: Number of top results to return
            
        Returns:
            List of (shift, plaintext, score) tuples
        """
        brute_force = BruteForce(self.cipher)
        results = brute_force.attack_with_scoring(ciphertext)
        return results[:top_n]
    
    def compare_with_english(self, text: str) -> Dict[str, float]:
        """
        Compare text's frequency distribution with English.
        
        Args:
            text: Text to analyze
            
        Returns:
            Dictionary with character->difference mapping
        """
        observed = self.analyze(text.upper())
        differences = {}
        charset_size = self.cipher.charset_size
        
        for char in self.cipher.charset:
            expected = ENGLISH_FREQUENCIES.get(char, 0.01 / charset_size)
            observed_val = observed.get(char, 0)
            differences[char] = observed_val - expected
        
        return differences
    
    def index_of_coincidence(self, text: str) -> float:
        """
        Calculate index of coincidence.
        Measures repetition pattern in text.
        
        Args:
            text: Text to analyze
            
        Returns:
            Index of coincidence value (0-1)
        """
        if len(text) < 2:
            return 0.0
        
        frequencies = {}
        for char in text:
            frequencies[char] = frequencies.get(char, 0) + 1
        
        ic = 0.0
        n = len(text)
        
        for count in frequencies.values():
            ic += count * (count - 1)
        
        ic /= (n * (n - 1))
        return ic
