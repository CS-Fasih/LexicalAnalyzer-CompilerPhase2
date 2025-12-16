#!/usr/bin/env python3
"""
Syntax Analyzer (Parser) for Compiler Construction
Phase 2 - Recursive Descent Parser with Symbol Table Generation
"""

import sys
from typing import List, Dict, Tuple, Optional
from lexical_analyzer import lexical_analyzer, read_file


class SymbolTableEntry:
    """Represents a single entry in the symbol table."""
    
    def __init__(self, lexeme: str, type_: str, scope: str, array_size: str = ""):
        self.lexeme = lexeme
        self.type = type_
        self.scope = scope
        self.array_size = array_size
    
    def __repr__(self):
        return f"SymbolTableEntry({self.lexeme}, {self.type}, {self.scope}, {self.array_size})"


class SymbolTable:
    """Manages the symbol table with scope tracking and duplicate detection."""
    
    def __init__(self):
        self.entries: List[SymbolTableEntry] = []
    
    def add_entry(self, lexeme: str, type_: str, scope: str, array_size: str = "") -> bool:
        """Add an entry to the symbol table. Returns False if duplicate in same scope."""
        # Check for duplicate in the same scope
        for entry in self.entries:
            if entry.lexeme == lexeme and entry.scope == scope:
                return False  # Duplicate found
        
        self.entries.append(SymbolTableEntry(lexeme, type_, scope, array_size))
        return True
    
    def display(self):
        """Display the symbol table in a formatted manner."""
        if not self.entries:
            print("\nSymbol Table is empty.")
            return
        
        print("\n" + "=" * 80)
        print("SYMBOL TABLE")
        print("-" * 80)
        print(f"{'Lexeme':<20} {'Type':<15} {'Scope':<20} {'Array Size':<15}")
        print("-" * 80)
        
        for entry in self.entries:
            array_size = entry.array_size if entry.array_size else "-"
            print(f"{entry.lexeme:<20} {entry.type:<15} {entry.scope:<20} {array_size:<15}")
        print("=" * 80)


class SyntaxAnalyzer:
    """Recursive Descent Parser for C-like language."""
    
    def __init__(self, tokens: List[Dict], errors: List[Tuple[str, int]]):
        self.tokens = tokens
        self.lexical_errors = errors
        self.current_index = 0
        self.syntax_errors = []
        self.symbol_table = SymbolTable()
        self.current_scope = "Global"
        self.has_errors = False
    
    def get_current_token(self) -> Optional[Dict]:
        """Get the current token without consuming it."""
        if self.current_index < len(self.tokens):
            return self.tokens[self.current_index]
        return None
    
    def peek_token(self, offset: int = 1) -> Optional[Dict]:
        """Peek at a token ahead without consuming."""
        index = self.current_index + offset
        if index < len(self.tokens):
            return self.tokens[index]
        return None
    
    def get_next_token(self) -> Optional[Dict]:
        """Consume and return the current token."""
        token = self.get_current_token()
        if token:
            self.current_index += 1
        return token
    
    def match(self, expected_lexeme: str = None, expected_token: str = None) -> bool:
        """Check if current token matches expected type or lexeme, and consume it."""
        current = self.get_current_token()
        
        if not current:
            return False
        
        # Match by lexeme (exact token value)
        if expected_lexeme and current['token'].lower() == expected_lexeme.lower():
            self.get_next_token()
            return True
        
        # Match by token type
        if expected_token and current['lexeme'] == expected_token:
            self.get_next_token()
            return True
        
        return False
    
    def report_error(self, message: str, line_no: int = None):
        """Report a syntax error with panic mode recovery."""
        if line_no is None:
            current = self.get_current_token()
            line_no = current['line_no'] if current else -1
        
        error_msg = f"Error at line {line_no}: {message}"
        self.syntax_errors.append(error_msg)
        self.has_errors = True
        print(error_msg)
    
    def panic_mode_recovery(self):
        """Skip tokens until a synchronization point (semicolon, brace, etc.)."""
        sync_tokens = [';', '}', '{']
        
        while self.current_index < len(self.tokens):
            current = self.get_current_token()
            if current and current['token'] in sync_tokens:
                if current['token'] == ';':
                    self.get_next_token()  # Consume the semicolon
                break
            self.get_next_token()
    
    def parse(self) -> bool:
        """Start parsing from the program rule."""
        print("\n" + "=" * 80)
        print("Starting Syntax Analysis...")
        print("-" * 80)
        
        if self.lexical_errors:
            print("\nLexical Errors Detected:")
            for error, line_no in self.lexical_errors:
                print(f"  Line {line_no}: {error}")
            print("\nCannot proceed with syntax analysis due to lexical errors.")
            return False
        
        try:
            self.program()
            
            # Check if all tokens have been consumed
            if self.current_index < len(self.tokens):
                current = self.get_current_token()
                self.report_error(f"Unexpected token '{current['token']}'", current['line_no'])
            
            if not self.has_errors:
                print("\n✓ Syntax Analysis Complete - No Errors Found!")
                self.symbol_table.display()
                return True
            else:
                print(f"\n✗ Syntax Analysis Completed with {len(self.syntax_errors)} error(s).")
                self.symbol_table.display()
                return False
                
        except Exception as e:
            print(f"\nCritical Error during parsing: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    # Grammar Rule 1: program -> function_def
    def program(self):
        """Parse the entire program (one or more function definitions)."""
        # Handle global declarations and function definitions
        while self.current_index < len(self.tokens):
            current = self.get_current_token()
            
            if not current:
                break
            
            # Check if it's a type specifier (could be global var or function)
            if current['lexeme'] == 'KEYWORD' and current['token'].lower() in ['int', 'char', 'void', 'float', 'double', 'long', 'short']:
                # Look ahead to determine if it's a function or variable
                next_token = self.peek_token(1)  # ID
                next_next = self.peek_token(2)   # ( or = or [ or ;
                
                if next_next and next_next['token'] == '(':
                    # It's a function definition
                    self.function_def()
                else:
                    # It's a global variable declaration
                    self.declaration()
            else:
                break
    
    # Grammar Rule 2: function_def -> type_specifier <ID> <(> type_specifier <)> compound_statement
    def function_def(self):
        """Parse a function definition."""
        current = self.get_current_token()
        if not current:
            return
        
        # Parse return type
        return_type = self.type_specifier()
        if not return_type:
            self.report_error("Expected type specifier for function")
            self.panic_mode_recovery()
            return
        
        # Parse function name
        func_name_token = self.get_current_token()
        if not func_name_token or func_name_token['lexeme'] not in ['ID', 'KEYWORD']:
            self.report_error("Expected function name")
            self.panic_mode_recovery()
            return
        
        func_name = func_name_token['token']
        self.get_next_token()
        
        # Add function to symbol table
        if not self.symbol_table.add_entry(func_name, "Function", "Global"):
            self.report_error(f"Duplicate function declaration '{func_name}'", func_name_token['line_no'])
        
        # Set scope to function name (or 'Main' if it's main function)
        self.current_scope = "Main" if func_name.lower() == "main" else func_name
        
        # Expect opening parenthesis
        if not self.match(expected_lexeme='('):
            self.report_error("Expected '(' after function name")
            self.panic_mode_recovery()
            return
        
        # Parse parameters (simplified: type_specifier or empty)
        current = self.get_current_token()
        if current and current['lexeme'] == 'KEYWORD':
            param_type = self.type_specifier()
            # Optionally parse parameter name
            param_token = self.get_current_token()
            if param_token and param_token['lexeme'] == 'ID':
                param_name = param_token['token']
                self.get_next_token()
                # Add parameter to symbol table
                if not self.symbol_table.add_entry(param_name, param_type, self.current_scope):
                    self.report_error(f"Duplicate parameter declaration '{param_name}'", param_token['line_no'])
        
        # Expect closing parenthesis
        if not self.match(expected_lexeme=')'):
            self.report_error("Expected ')' after function parameters")
            self.panic_mode_recovery()
            return
        
        # Parse compound statement (function body)
        self.compound_statement()
        
        # Reset scope
        self.current_scope = "Global"
    
    # Grammar Rule 11: type_specifier -> <INT> | <CHAR> | <VOID>
    def type_specifier(self) -> Optional[str]:
        """Parse a type specifier and return the type."""
        current = self.get_current_token()
        
        if not current:
            return None
        
        if current['lexeme'] == 'KEYWORD' and current['token'].lower() in ['int', 'char', 'void', 'float', 'double', 'long', 'short']:
            type_name = current['token'].lower()
            self.get_next_token()
            return type_name
        
        return None
    
    # Grammar Rule 3: compound_statement -> <{> statement_list <}>
    def compound_statement(self):
        """Parse a compound statement (block of code)."""
        if not self.match(expected_lexeme='{'):
            self.report_error("Expected '{' to start compound statement")
            self.panic_mode_recovery()
            return
        
        self.statement_list()
        
        if not self.match(expected_lexeme='}'):
            self.report_error("Expected '}' to close compound statement")
            self.panic_mode_recovery()
            return
    
    # Grammar Rule 4: statement_list -> statement statement_list | epsilon
    def statement_list(self):
        """Parse a list of statements."""
        while True:
            current = self.get_current_token()
            
            if not current or current['token'] == '}':
                break  # End of statement list
            
            self.statement()
    
    # Grammar Rule 5: statement -> compound_statement | expression_statement | selection_statement | iteration_statement | declaration
    def statement(self):
        """Parse a single statement."""
        current = self.get_current_token()
        
        if not current:
            return
        
        # Compound statement
        if current['token'] == '{':
            self.compound_statement()
        
        # Selection statement (if)
        elif current['token'].lower() == 'if':
            self.selection_statement()
        
        # Iteration statement (while, for)
        elif current['token'].lower() in ['while', 'for']:
            self.iteration_statement()
        
        # Return statement
        elif current['token'].lower() == 'return':
            self.return_statement()
        
        # Declaration (type specifier)
        elif current['lexeme'] == 'KEYWORD' and current['token'].lower() in ['int', 'char', 'void', 'float', 'double', 'long', 'short']:
            self.declaration()
        
        # Expression statement or empty statement
        else:
            self.expression_statement()
    
    def return_statement(self):
        """Parse a return statement."""
        if not self.match(expected_lexeme='return'):
            return
        
        # Optional return value
        current = self.get_current_token()
        if current and current['token'] != ';':
            self.expression()
        
        if not self.match(expected_lexeme=';'):
            self.report_error("Expected ';' after return statement")
            self.panic_mode_recovery()
            return
    
    # Grammar Rule 10: declaration -> type_specifier init_declarator_list <;>
    def declaration(self):
        """Parse a variable declaration."""
        # Parse type
        var_type = self.type_specifier()
        if not var_type:
            self.report_error("Expected type specifier in declaration")
            self.panic_mode_recovery()
            return
        
        # Parse declarator list (variables)
        self.init_declarator_list(var_type)
        
        # Expect semicolon
        if not self.match(expected_lexeme=';'):
            self.report_error("Expected ';' after declaration")
            self.panic_mode_recovery()
            return
    
    def init_declarator_list(self, var_type: str):
        """Parse one or more variable declarations."""
        while True:
            current = self.get_current_token()
            
            if not current or current['lexeme'] != 'ID':
                self.report_error("Expected variable name in declaration")
                self.panic_mode_recovery()
                return
            
            var_name = current['token']
            var_line = current['line_no']
            self.get_next_token()
            
            array_size = ""
            
            # Check for array declaration
            if self.match(expected_lexeme='['):
                size_token = self.get_current_token()
                if size_token and size_token['lexeme'] == 'INT_CONST':
                    array_size = size_token['token']
                    self.get_next_token()
                
                if not self.match(expected_lexeme=']'):
                    self.report_error("Expected ']' after array size")
                    self.panic_mode_recovery()
                    return
            
            # Add to symbol table
            if not self.symbol_table.add_entry(var_name, var_type, self.current_scope, array_size):
                self.report_error(f"Duplicate variable declaration '{var_name}' in scope '{self.current_scope}'", var_line)
            
            # Check for initialization
            if self.match(expected_lexeme='='):
                self.expression()
            
            # Check for more declarations (comma-separated)
            if self.match(expected_lexeme=','):
                continue
            else:
                break
    
    # Grammar Rule 6: expression_statement -> expression <;> | <;>
    def expression_statement(self):
        """Parse an expression statement."""
        current = self.get_current_token()
        
        # Empty statement
        if current and current['token'] == ';':
            self.get_next_token()
            return
        
        # Expression followed by semicolon
        self.expression()
        
        if not self.match(expected_lexeme=';'):
            self.report_error("Expected ';' after expression")
            self.panic_mode_recovery()
            return
    
    # Grammar Rule 7: selection_statement -> <IF> <(> expression <)> compound_statement | <IF> <(> expression <)> compound_statement <ELSE> compound_statement
    def selection_statement(self):
        """Parse an if statement (with optional else)."""
        if not self.match(expected_lexeme='if'):
            return
        
        if not self.match(expected_lexeme='('):
            self.report_error("Expected '(' after 'if'")
            self.panic_mode_recovery()
            return
        
        self.expression()
        
        if not self.match(expected_lexeme=')'):
            self.report_error("Expected ')' after condition")
            self.panic_mode_recovery()
            return
        
        self.compound_statement()
        
        # Optional else clause
        current = self.get_current_token()
        if current and current['token'].lower() == 'else':
            self.get_next_token()
            self.compound_statement()
    
    # Grammar Rule 8: iteration_statement -> <WHILE> <(> expression <)> compound_statement | <FOR> <(> expression <;> expression <;> expression <)> compound_statement
    def iteration_statement(self):
        """Parse a while or for loop."""
        current = self.get_current_token()
        
        if not current:
            return
        
        if current['token'].lower() == 'while':
            self.get_next_token()
            
            if not self.match(expected_lexeme='('):
                self.report_error("Expected '(' after 'while'")
                self.panic_mode_recovery()
                return
            
            self.expression()
            
            if not self.match(expected_lexeme=')'):
                self.report_error("Expected ')' after condition")
                self.panic_mode_recovery()
                return
            
            self.compound_statement()
        
        elif current['token'].lower() == 'for':
            self.get_next_token()
            
            if not self.match(expected_lexeme='('):
                self.report_error("Expected '(' after 'for'")
                self.panic_mode_recovery()
                return
            
            # Initialization
            self.expression()
            
            if not self.match(expected_lexeme=';'):
                self.report_error("Expected ';' after for initialization")
                self.panic_mode_recovery()
                return
            
            # Condition
            self.expression()
            
            if not self.match(expected_lexeme=';'):
                self.report_error("Expected ';' after for condition")
                self.panic_mode_recovery()
                return
            
            # Increment
            self.expression()
            
            if not self.match(expected_lexeme=')'):
                self.report_error("Expected ')' after for clauses")
                self.panic_mode_recovery()
                return
            
            self.compound_statement()
    
    # Grammar Rule 9: expression -> simple_expression | simple_expression rel_op simple_expression
    def expression(self):
        """Parse an expression."""
        # Check for assignment expression (ID = expression)
        current = self.get_current_token()
        if current and current['lexeme'] in ['ID', 'KEYWORD']:
            next_token = self.peek_token(1)
            
            # Array indexing before assignment
            if next_token and next_token['token'] == '[':
                self.get_next_token()  # consume ID
                self.get_next_token()  # consume [
                self.expression()
                if not self.match(expected_lexeme=']'):
                    self.report_error("Expected ']' after array index")
                    return
                
                # Check for assignment after array indexing
                if self.match(expected_lexeme='='):
                    self.expression()
                    return
            
            # Simple assignment
            elif next_token and next_token['token'] in ['=', '+=', '-=', '*=', '/=']:
                self.get_next_token()  # consume ID
                self.get_next_token()  # consume operator
                self.expression()
                return
        
        self.simple_expression()
        
        # Check for relational operator
        current = self.get_current_token()
        if current and current['lexeme'] == 'OPERATOR' and current['token'] in ['==', '!=', '<', '>', '<=', '>=']:
            self.get_next_token()
            self.simple_expression()
    
    def simple_expression(self):
        """Parse a simple expression (terms with additive operators)."""
        self.term()
        
        # Handle additive operators
        while True:
            current = self.get_current_token()
            if current and current['lexeme'] == 'OPERATOR' and current['token'] in ['+', '-', '||']:
                self.get_next_token()
                self.term()
            else:
                break
    
    def term(self):
        """Parse a term (factors with multiplicative operators)."""
        self.factor()
        
        # Handle multiplicative operators
        while True:
            current = self.get_current_token()
            if current and current['lexeme'] == 'OPERATOR' and current['token'] in ['*', '/', '%', '&&']:
                self.get_next_token()
                self.factor()
            else:
                break
    
    def factor(self):
        """Parse a factor (primary expression)."""
        current = self.get_current_token()
        
        if not current:
            return
        
        # Parenthesized expression
        if current['token'] == '(':
            self.get_next_token()
            self.expression()
            if not self.match(expected_lexeme=')'):
                self.report_error("Expected ')' after expression")
                self.panic_mode_recovery()
                return
        
        # Unary operator
        elif current['lexeme'] == 'OPERATOR' and current['token'] in ['+', '-', '!', '++', '--']:
            self.get_next_token()
            self.factor()
        
        # Identifier (variable or function call)
        elif current['lexeme'] == 'ID':
            self.get_next_token()
            
            # Check for array indexing
            if self.match(expected_lexeme='['):
                self.expression()
                if not self.match(expected_lexeme=']'):
                    self.report_error("Expected ']' after array index")
                    self.panic_mode_recovery()
                    return
            
            # Check for function call
            elif self.match(expected_lexeme='('):
                # Parse arguments (simplified)
                if not self.match(expected_lexeme=')'):
                    self.expression()
                    while self.match(expected_lexeme=','):
                        self.expression()
                    
                    if not self.match(expected_lexeme=')'):
                        self.report_error("Expected ')' after function arguments")
                        self.panic_mode_recovery()
                        return
            
            # Postfix operators
            current_after = self.get_current_token()
            if current_after and current_after['lexeme'] == 'OPERATOR' and current_after['token'] in ['++', '--']:
                self.get_next_token()
        
        # Constants
        elif current['lexeme'] in ['INT_CONST', 'FLOAT_CONST', 'CHAR_CONST', 'STRING_CONST']:
            self.get_next_token()
        
        # Keywords that can be used as identifiers in expressions
        elif current['lexeme'] == 'KEYWORD':
            self.get_next_token()
        
        else:
            self.report_error(f"Unexpected token '{current['token']}' in expression")
            self.get_next_token()


def main():
    """Main driver code for syntax analysis."""
    print("=" * 80)
    print("COMPILER CONSTRUCTION - PHASE 2: SYNTAX ANALYZER")
    print("=" * 80)
    
    # Read input file
    input_file = sys.argv[1] if len(sys.argv) > 1 else "input.c"
    try:
        source_code = read_file(input_file)
        print(f"\n✓ Successfully read input file: {input_file}")
    except Exception as e:
        print(f"\n✗ Error reading file: {e}")
        return
    
    # Phase 1: Lexical Analysis
    print("\nRunning Phase 1: Lexical Analysis...")
    tokens, lexical_errors = lexical_analyzer(source_code)
    print(f"  Tokens found: {len(tokens)}")
    print(f"  Lexical errors: {len(lexical_errors)}")
    
    # Phase 2: Syntax Analysis
    print("\nRunning Phase 2: Syntax Analysis...")
    parser = SyntaxAnalyzer(tokens, lexical_errors)
    success = parser.parse()
    
    if success:
        print("\n" + "=" * 80)
        print("✓ COMPILATION SUCCESSFUL")
        print("=" * 80)
    else:
        print("\n" + "=" * 80)
        print("✗ COMPILATION FAILED")
        print("=" * 80)


if __name__ == "__main__":
    main()
