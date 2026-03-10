"""
Caesar Cipher Tool - Advanced GUI Application
Complete tool for encryption, decryption, and cryptanalysis
"""

import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import time
import sys
import os

# Add scripts directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cipher_engine import CaesarCipher
from cryptanalysis import BruteForce, FrequencyAnalysis
from visualization import FrequencyVisualizer
from file_handler import FileManager
from utils import (validate_shift, validate_text, validate_charset,
                   format_time, calculate_text_statistics, truncate_string)


class CaesarCipherGUI:
    """Main GUI application for Caesar Cipher tool."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Caesar Cipher Encryption & Cryptanalysis Tool")
        self.root.geometry("1000x800")
        
        # Initialize components
        self.cipher = CaesarCipher()
        self.brute_force = BruteForce(self.cipher)
        self.frequency_analysis = FrequencyAnalysis(self.cipher)
        self.visualizer = FrequencyVisualizer(self.cipher)
        self.file_manager = FileManager()
        
        # Current file
        self.current_file = None
        
        # Create GUI
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title = ttk.Label(main_frame, text="Caesar Cipher Tool", 
                         font=("Arial", 16, "bold"))
        title.pack(pady=5)
        
        # Input section
        self._create_input_section(main_frame)
        
        # Control section
        self._create_control_section(main_frame)
        
        # Output section
        self._create_output_section(main_frame)
        
        # Status section
        self._create_status_section(main_frame)
        
        # Metrics section
        self._create_metrics_section(main_frame)
    
    def _create_input_section(self, parent):
        """Create input text area and controls."""
        frame = ttk.LabelFrame(parent, text="Input", padding=10)
        frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Input text area
        self.input_text = scrolledtext.ScrolledText(frame, height=6, width=80, 
                                                    font=("Courier", 10))
        self.input_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Key section
        key_frame = ttk.Frame(frame)
        key_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(key_frame, text="Shift Key:").pack(side=tk.LEFT, padx=5)
        self.key_input = ttk.Spinbox(key_frame, from_=1, to=26, width=5)
        self.key_input.set(3)
        self.key_input.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(key_frame, text="Charset:").pack(side=tk.LEFT, padx=5)
        self.charset_combo = ttk.Combobox(key_frame, width=20, state="readonly")
        self.charset_combo['values'] = ('ASCII Printable', 'Uppercase Only', 
                                       'Lowercase Only', 'Alphanumeric')
        self.charset_combo.set('ASCII Printable')
        self.charset_combo.pack(side=tk.LEFT, padx=5)
        self.charset_combo.bind('<<ComboboxSelected>>', self._on_charset_changed)
    
    def _create_control_section(self, parent):
        """Create control buttons."""
        frame = ttk.LabelFrame(parent, text="Operations", padding=10)
        frame.pack(fill=tk.X, padx=5, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X)
        
        # Encryption buttons
        ttk.Button(button_frame, text="🔒 Encrypt", command=self._encrypt).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_frame, text="🔓 Decrypt", command=self._decrypt).pack(side=tk.LEFT, padx=3)
        
        # Analysis buttons
        ttk.Button(button_frame, text="🔨 Brute Force", command=self._brute_force_attack).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_frame, text="📊 Frequency Analysis", command=self._frequency_analysis_attack).pack(side=tk.LEFT, padx=3)
        
        # File buttons
        ttk.Button(button_frame, text="📂 Load File", command=self._load_file).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_frame, text="💾 Save Output", command=self._save_output).pack(side=tk.LEFT, padx=3)
        
        # Utility buttons
        ttk.Button(button_frame, text="🔄 Clear All", command=self._clear_all).pack(side=tk.LEFT, padx=3)
    
    def _create_output_section(self, parent):
        """Create output text area."""
        frame = ttk.LabelFrame(parent, text="Output", padding=10)
        frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.output_text = scrolledtext.ScrolledText(frame, height=6, width=80,
                                                     font=("Courier", 10))
        self.output_text.pack(fill=tk.BOTH, expand=True)
    
    def _create_status_section(self, parent):
        """Create status message area."""
        frame = ttk.LabelFrame(parent, text="Status", padding=10)
        frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.status_text = tk.Label(frame, text="Ready", fg="green", 
                                   wraplength=900, justify=tk.LEFT)
        self.status_text.pack(fill=tk.X)
    
    def _create_metrics_section(self, parent):
        """Create metrics display area."""
        frame = ttk.LabelFrame(parent, text="Metrics", padding=10)
        frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.metrics_text = tk.Label(frame, text="Input: 0 chars | Output: 0 chars | Time: 0s",
                                    fg="blue", justify=tk.LEFT)
        self.metrics_text.pack(fill=tk.X)
    
    def _update_charset(self):
        """Update cipher charset based on selection."""
        selection = self.charset_combo.get()
        
        if selection == 'ASCII Printable':
            self.cipher.charset = CaesarCipher.ASCII_PRINTABLE
        elif selection == 'Uppercase Only':
            self.cipher.charset = CaesarCipher.UPPERCASE
        elif selection == 'Lowercase Only':
            self.cipher.charset = CaesarCipher.LOWERCASE
        elif selection == 'Alphanumeric':
            self.cipher.charset = CaesarCipher.ALPHANUMERIC
        
        self.cipher.charset_size = len(self.cipher.charset)
        self.key_input.config(to=self.cipher.charset_size)
    
    def _on_charset_changed(self, event=None):
        """Handle charset selection change."""
        self._update_charset()
    
    def _get_shift_key(self) -> int:
        """Get and validate shift key."""
        try:
            shift = int(self.key_input.get())
            if not validate_shift(shift, self.cipher.charset_size):
                raise ValueError("Shift out of valid range")
            return shift
        except ValueError as e:
            messagebox.showerror("Invalid Shift", f"Invalid shift key: {str(e)}")
            return None
    
    def _encrypt(self):
        """Encrypt the input text."""
        plaintext = self.input_text.get("1.0", tk.END).strip()
        
        if not validate_text(plaintext):
            messagebox.showerror("Error", "Input text is empty")
            return
        
        shift = self._get_shift_key()
        if shift is None:
            return
        
        self._update_charset()
        
        start_time = time.time()
        ciphertext = self.cipher.encrypt(plaintext, shift)
        execution_time = time.time() - start_time
        
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", ciphertext)
        
        self._update_status(f"✓ Encryption successful | Shift: {shift} | Time: {format_time(execution_time)}")
        self._update_metrics(plaintext, ciphertext, execution_time)
    
    def _decrypt(self):
        """Decrypt the input text."""
        ciphertext = self.input_text.get("1.0", tk.END).strip()
        
        if not validate_text(ciphertext):
            messagebox.showerror("Error", "Input text is empty")
            return
        
        shift = self._get_shift_key()
        if shift is None:
            return
        
        self._update_charset()
        
        start_time = time.time()
        plaintext = self.cipher.decrypt(ciphertext, shift)
        execution_time = time.time() - start_time
        
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", plaintext)
        
        self._update_status(f"✓ Decryption successful | Shift: {shift} | Time: {format_time(execution_time)}")
        self._update_metrics(ciphertext, plaintext, execution_time)
    
    def _brute_force_attack(self):
        """Perform brute force attack on ciphertext."""
        ciphertext = self.input_text.get("1.0", tk.END).strip()
        
        if not validate_text(ciphertext):
            messagebox.showerror("Error", "Input text is empty")
            return
        
        self._update_charset()
        
        start_time = time.time()
        results = self.brute_force.attack_with_scoring(ciphertext)
        execution_time = time.time() - start_time
        
        # Display top results
        output = "BRUTE FORCE ATTACK RESULTS (Top 10):\n"
        output += "="*80 + "\n\n"
        
        for i, (shift, plaintext, score) in enumerate(results[:10], 1):
            output += f"[{i}] Shift: {shift} | Score: {score:.4f}\n"
            output += f"    {truncate_string(plaintext, 70)}\n\n"
        
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", output)
        
        entropy = CaesarCipher.calculate_entropy(ciphertext)
        self._update_status(f"✓ Brute force complete | Entropy: {entropy:.3f} | Time: {format_time(execution_time)}")
        self._update_metrics(ciphertext, output, execution_time)
    
    def _frequency_analysis_attack(self):
        """Perform frequency analysis on ciphertext."""
        ciphertext = self.input_text.get("1.0", tk.END).strip()
        
        if not validate_text(ciphertext):
            messagebox.showerror("Error", "Input text is empty")
            return
        
        self._update_charset()
        
        start_time = time.time()
        
        # Get probable shifts
        probable_shifts = self.frequency_analysis.get_probable_shifts(ciphertext, top_n=5)
        
        # Calculate index of coincidence
        ic = self.frequency_analysis.index_of_coincidence(ciphertext)
        
        execution_time = time.time() - start_time
        
        output = "FREQUENCY ANALYSIS RESULTS:\n"
        output += "="*80 + "\n\n"
        output += f"Index of Coincidence: {ic:.4f}\n"
        output += f"Shannon Entropy: {CaesarCipher.calculate_entropy(ciphertext):.4f}\n\n"
        output += "Most Probable Shifts:\n"
        output += "-"*80 + "\n\n"
        
        for i, (shift, plaintext, score) in enumerate(probable_shifts, 1):
            output += f"[{i}] Shift: {shift} | Score: {score:.4f}\n"
            output += f"    {truncate_string(plaintext, 70)}\n\n"
        
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", output)
        
        # Offer to show visualization
        if messagebox.askyesno("Visualization", "Show frequency comparison chart?"):
            self.visualizer.compare_with_english(ciphertext)
        
        self._update_status(f"✓ Frequency analysis complete | IC: {ic:.4f} | Time: {format_time(execution_time)}")
        self._update_metrics(ciphertext, output, execution_time)
    
    def _load_file(self):
        """Load text from file."""
        filepath = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), 
                                                        ("All files", "*.*")])
        if not filepath:
            return
        
        try:
            content = self.file_manager.read_file(filepath)
            self.input_text.delete("1.0", tk.END)
            self.input_text.insert("1.0", content)
            self.current_file = filepath
            
            file_info = self.file_manager.get_file_info(filepath)
            self._update_status(f"✓ File loaded: {os.path.basename(filepath)} | {file_info['size_kb']} KB | {file_info['lines']} lines")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")
    
    def _save_output(self):
        """Save output to file."""
        output = self.output_text.get("1.0", tk.END).strip()
        
        if not output:
            messagebox.showerror("Error", "No output to save")
            return
        
        filepath = filedialog.asksaveasfilename(defaultextension=".txt",
                                               filetypes=[("Text files", "*.txt"),
                                                         ("All files", "*.*")])
        if not filepath:
            return
        
        try:
            self.file_manager.write_file(filepath, output)
            self._update_status(f"✓ Output saved to: {os.path.basename(filepath)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def _clear_all(self):
        """Clear all text areas."""
        if messagebox.askyesno("Clear All", "Clear all input and output?"):
            self.input_text.delete("1.0", tk.END)
            self.output_text.delete("1.0", tk.END)
            self._update_status("Ready")
            self._update_metrics("", "", 0)
    
    def _update_status(self, message: str):
        """Update status message."""
        self.status_text.config(text=message)
    
    def _update_metrics(self, input_text: str, output_text: str, execution_time: float):
        """Update metrics display."""
        entropy = CaesarCipher.calculate_entropy(input_text)
        metrics = f"Input: {len(input_text)} chars | Output: {len(output_text)} chars | Entropy: {entropy:.3f} | Time: {format_time(execution_time)}"
        self.metrics_text.config(text=metrics)


def main():
    """Main entry point."""
    root = tk.Tk()
    app = CaesarCipherGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
