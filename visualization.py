"""
Visualization Tools for Caesar Cipher Analysis
Creates graphs and visualizations using matplotlib
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from typing import Dict, List
from cipher_engine import CaesarCipher


# English language frequencies for comparison
ENGLISH_FREQUENCIES = {
    'E': 0.1270, 'T': 0.0905, 'A': 0.0817, 'O': 0.0751, 'I': 0.0697,
    'N': 0.0674, 'S': 0.0633, 'H': 0.0609, 'R': 0.0599, 'D': 0.0425,
    'L': 0.0403, 'C': 0.0278, 'U': 0.0276, 'M': 0.0241, 'W': 0.0236,
    'F': 0.0223, 'G': 0.0202, 'Y': 0.0197, 'P': 0.0193, 'B': 0.0149,
    'V': 0.0098, 'K': 0.0077, 'J': 0.0015, 'X': 0.0015, 'Q': 0.0010,
    'Z': 0.0007, ' ': 0.1250
}


class FrequencyVisualizer:
    """
    Visualization tools for frequency analysis results.
    """
    
    def __init__(self, cipher: CaesarCipher = None):
        """
        Initialize visualizer.
        
        Args:
            cipher: CaesarCipher instance. Creates default if None.
        """
        self.cipher = cipher or CaesarCipher()
    
    def plot_character_frequency(self, text: str, title: str = "Character Frequency Analysis"):
        """
        Create and display a bar chart of character frequencies.
        
        Args:
            text: Text to analyze
            title: Title for the chart
        """
        frequencies = self.cipher.get_frequency_distribution(text.upper())
        
        # Sort by frequency
        chars = sorted(frequencies.keys(), key=lambda x: frequencies[x], reverse=True)
        freqs = [frequencies[c] for c in chars]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(14, 6))
        
        # Color bars based on frequency
        colors = ['#1f77b4' if f > 0.05 else '#ff7f0e' if f > 0.02 else '#2ca02c' 
                  for f in freqs]
        
        bars = ax.bar(chars, freqs, color=colors, edgecolor='black', linewidth=0.5)
        
        ax.set_xlabel('Character', fontsize=12, fontweight='bold')
        ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels on bars
        for bar, freq in zip(bars, freqs):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{freq:.3f}', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.show()
    
    def compare_with_english(self, text: str):
        """
        Create and display a comparison chart between text and English frequency.
        
        Args:
            text: Text to analyze
        """
        text_upper = text.upper()
        text_freq = self.cipher.get_frequency_distribution(text_upper)
        
        # Get top 15 characters from text
        chars = sorted(text_freq.keys(), key=lambda x: text_freq[x], reverse=True)[:15]
        
        text_freqs = [text_freq.get(c, 0) for c in chars]
        english_freqs = [ENGLISH_FREQUENCIES.get(c, 0) for c in chars]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(14, 6))
        
        x = range(len(chars))
        width = 0.35
        
        bars1 = ax.bar([i - width/2 for i in x], text_freqs, width, 
                       label='Input Text', color='#1f77b4', edgecolor='black', linewidth=0.5)
        bars2 = ax.bar([i + width/2 for i in x], english_freqs, width,
                       label='English Average', color='#ff7f0e', edgecolor='black', linewidth=0.5)
        
        ax.set_xlabel('Character', fontsize=12, fontweight='bold')
        ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax.set_title('Character Frequency Comparison: Text vs English', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(chars)
        ax.legend(fontsize=11)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.show()
    
    def plot_brute_force_scores(self, scores: List[tuple], top_n: int = 10):
        """
        Visualize brute force attack scores.
        
        Args:
            scores: List of (shift, plaintext, score) tuples
            top_n: Number of top results to display
        """
        top_scores = scores[:top_n]
        shifts = [s[0] for s in top_scores]
        score_values = [s[2] for s in top_scores]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colors = ['#2ca02c' if i == 0 else '#1f77b4' for i in range(len(shifts))]
        bars = ax.bar(range(len(shifts)), score_values, color=colors, 
                     edgecolor='black', linewidth=0.5)
        
        ax.set_xlabel('Rank', fontsize=12, fontweight='bold')
        ax.set_ylabel('Chi-Squared Score', fontsize=12, fontweight='bold')
        ax.set_title(f'Top {top_n} Brute Force Attack Results', fontsize=14, fontweight='bold')
        ax.set_xticks(range(len(shifts)))
        ax.set_xticklabels([f"Shift: {s}" for s in shifts], rotation=45)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels
        for bar, score in zip(bars, score_values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{score:.3f}', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.show()
    
    def plot_entropy_comparison(self, texts: Dict[str, str]):
        """
        Compare entropy of multiple texts.
        
        Args:
            texts: Dictionary with name->text mapping
        """
        names = list(texts.keys())
        entropies = [CaesarCipher.calculate_entropy(texts[name]) for name in names]
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'][:len(names)]
        bars = ax.bar(names, entropies, color=colors, edgecolor='black', linewidth=0.5)
        
        ax.set_ylabel('Shannon Entropy', fontsize=12, fontweight='bold')
        ax.set_title('Shannon Entropy Comparison', fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        ax.set_ylim(0, 8)
        
        # Add value labels
        for bar, entropy in zip(bars, entropies):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{entropy:.2f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        plt.tight_layout()
        plt.show()
