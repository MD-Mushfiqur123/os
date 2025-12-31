"""
PyOS Calculator - Scientific calculator application
"""
import math
import re
from typing import List, Optional

class Calculator:
    def __init__(self):
        self.display = "0"
        self.history: List[str] = []
        self.memory = 0.0
        self.radians = False
    
    def input_char(self, char: str):
        """Input a character"""
        if char.isdigit() or char == '.':
            if self.display == "0" and char != '.':
                self.display = char
            else:
                self.display += char
        elif char in "+-*/^":
            if self.display and self.display[-1] not in "+-*/^":
                self.display += char
        elif char == '(' or char == ')':
            self.display += char
    
    def clear(self):
        """Clear display"""
        self.display = "0"
    
    def clear_entry(self):
        """Clear current entry"""
        self.display = "0"
    
    def backspace(self):
        """Backspace"""
        if len(self.display) > 1:
            self.display = self.display[:-1]
        else:
            self.display = "0"
    
    def evaluate(self) -> bool:
        """Evaluate expression"""
        try:
            expression = self.display.replace('^', '**')
            # Replace math functions
            expression = re.sub(r'sin\(', 'math.sin(', expression)
            expression = re.sub(r'cos\(', 'math.cos(', expression)
            expression = re.sub(r'tan\(', 'math.tan(', expression)
            expression = re.sub(r'ln\(', 'math.log(', expression)
            expression = re.sub(r'log\(', 'math.log10(', expression)
            expression = re.sub(r'sqrt\(', 'math.sqrt(', expression)
            expression = re.sub(r'exp\(', 'math.exp(', expression)
            
            result = eval(expression, {"__builtins__": {}, "math": math})
            
            if isinstance(result, (int, float)):
                if result == int(result):
                    self.display = str(int(result))
                else:
                    self.display = str(result)
                self.history.append(f"{self.display} = {result}")
                return True
        except:
            self.display = "Error"
            return False
        return False
    
    def sin(self):
        """Sine function"""
        try:
            value = float(self.display)
            if not self.radians:
                value = math.radians(value)
            result = math.sin(value)
            self.display = str(result)
        except:
            self.display = "Error"
    
    def cos(self):
        """Cosine function"""
        try:
            value = float(self.display)
            if not self.radians:
                value = math.radians(value)
            result = math.cos(value)
            self.display = str(result)
        except:
            self.display = "Error"
    
    def tan(self):
        """Tangent function"""
        try:
            value = float(self.display)
            if not self.radians:
                value = math.radians(value)
            result = math.tan(value)
            self.display = str(result)
        except:
            self.display = "Error"
    
    def sqrt(self):
        """Square root"""
        try:
            value = float(self.display)
            if value >= 0:
                result = math.sqrt(value)
                self.display = str(result)
            else:
                self.display = "Error"
        except:
            self.display = "Error"
    
    def power(self, exponent: float = 2.0):
        """Power function"""
        try:
            base = float(self.display)
            result = base ** exponent
            self.display = str(result)
        except:
            self.display = "Error"
    
    def memory_store(self):
        """Store in memory"""
        try:
            self.memory = float(self.display)
        except:
            pass
    
    def memory_recall(self):
        """Recall from memory"""
        self.display = str(self.memory)
    
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0.0
    
    def memory_add(self):
        """Add to memory"""
        try:
            self.memory += float(self.display)
        except:
            pass
    
    def get_display(self) -> str:
        """Get display value"""
        return self.display
    
    def get_history(self) -> List[str]:
        """Get calculation history"""
        return self.history[-10:]  # Last 10 entries

