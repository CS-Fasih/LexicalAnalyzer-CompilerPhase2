# Phase 2: Syntax Analyzer Implementation Guide

## Overview
This document describes the implementation of Phase 2 of the compiler construction project - the **Syntax Analyzer (Parser)** with integrated Symbol Table generation.

## Features Implemented

### 1. Recursive Descent Parser (Top-Down)
- Implements all grammar rules using recursive function calls
- Each grammar rule has a corresponding method in the `SyntaxAnalyzer` class
- Validates syntax of C-like programs

### 2. Single-Pass Compilation
- Lexical analysis and syntax analysis in one pass
- Symbol table generation happens during parsing
- No separate passes needed

### 3. Symbol Table Generation
The symbol table tracks:
- **Lexeme**: Variable/function name
- **Type**: Data type (int, char, void, float, etc.) or "Function"
- **Scope**: Global, Main, or specific function name
- **Array Size**: Size if array, otherwise empty

Features:
- Detects duplicate declarations in the same scope
- Supports arrays with size tracking
- Function parameter tracking
- Global and local scope management

### 4. Error Handling (Panic Mode Recovery)
When errors are detected:
- Specific error message with line number
- Skip to next synchronization point (semicolon, brace)
- Continue parsing remaining code
- Report all errors found

## Grammar Rules Implemented

```
1. program -> function_def
2. function_def -> type_specifier <ID> <(> type_specifier <)> compound_statement
3. compound_statement -> <{> statement_list <}>
4. statement_list -> statement statement_list | epsilon
5. statement -> compound_statement | expression_statement | selection_statement | iteration_statement | declaration
6. expression_statement -> expression <;> | <;>
7. selection_statement -> <IF> <(> expression <)> compound_statement | <IF> <(> expression <)> compound_statement <ELSE> compound_statement
8. iteration_statement -> <WHILE> <(> expression <)> compound_statement | <FOR> <(> expression <;> expression <;> expression <)> compound_statement
9. expression -> simple_expression | simple_expression rel_op simple_expression
10. declaration -> type_specifier init_declarator_list <;>
11. type_specifier -> <INT> | <CHAR> | <VOID>
```

Additional rules for completeness:
- simple_expression -> term ((+|-|) term)*
- term -> factor ((*|/|%) factor)*
- factor -> ID | CONST | (expression) | unary_op factor
- return_statement -> return [expression] ;

## Architecture

### Class: `SymbolTableEntry`
Represents a single symbol table entry with fields:
- lexeme
- type
- scope
- array_size

### Class: `SymbolTable`
Manages the symbol table:
- `add_entry()`: Add new entry, returns False if duplicate
- `display()`: Format and print the table

### Class: `SyntaxAnalyzer`
Main parser class with methods:

#### Token Management
- `get_current_token()`: Peek at current token
- `peek_token(offset)`: Look ahead without consuming
- `get_next_token()`: Consume and return token
- `match(expected)`: Check and consume expected token

#### Error Handling
- `report_error(message, line_no)`: Report syntax error
- `panic_mode_recovery()`: Skip to synchronization point

#### Grammar Rule Methods
- `program()`: Entry point
- `function_def()`: Parse function definitions
- `compound_statement()`: Parse code blocks
- `statement()`: Parse individual statements
- `declaration()`: Parse variable declarations
- `expression()`: Parse expressions with assignments
- `selection_statement()`: Parse if-else
- `iteration_statement()`: Parse while/for loops
- `return_statement()`: Parse return statements

## Usage

### Basic Usage
```bash
python3 syntax_analyzer.py [input_file]
```

If no file specified, defaults to `input.c`.

### Example
```bash
python3 syntax_analyzer.py valid_input.c
```

## Output Examples

### Successful Parse
```
================================================================================
COMPILER CONSTRUCTION - PHASE 2: SYNTAX ANALYZER
================================================================================

✓ Successfully read input file: valid_input.c

Running Phase 1: Lexical Analysis...
  Tokens found: 105
  Lexical errors: 0

Running Phase 2: Syntax Analysis...

================================================================================
Starting Syntax Analysis...
--------------------------------------------------------------------------------

✓ Syntax Analysis Complete - No Errors Found!

================================================================================
SYMBOL TABLE
--------------------------------------------------------------------------------
Lexeme               Type            Scope                Array Size     
--------------------------------------------------------------------------------
global_var           int             Global               -              
status               char            Global               -              
main                 Function        Global               -              
count                int             Main                 -              
numbers              int             Main                 10             
grade                char            Main                 -              
calculate            Function        Global               -              
x                    int             calculate            -              
result               int             calculate            -              
================================================================================

================================================================================
✓ COMPILATION SUCCESSFUL
================================================================================
```

### Error Detection
```
================================================================================
Starting Syntax Analysis...
--------------------------------------------------------------------------------
Error at line 7: Expected ';' after declaration
Error at line 11: Expected ';' after declaration
Error at line 14: Duplicate variable declaration 'c' in scope 'Main'
Error at line 21: Expected ')' after condition
Error at line -1: Expected '}' to close compound statement

✗ Syntax Analysis Completed with 5 error(s).

================================================================================
SYMBOL TABLE
--------------------------------------------------------------------------------
Lexeme               Type            Scope                Array Size     
--------------------------------------------------------------------------------
global_x             int             Global               -              
global_y             int             Global               -              
main                 Function        Global               -              
a                    int             Main                 -              
c                    int             Main                 -              
================================================================================

================================================================================
✗ COMPILATION FAILED
================================================================================
```

## Test Files Provided

1. **valid_input.c**: Valid C program demonstrating all features
   - Global variables
   - Main function
   - Arrays, loops, conditionals
   - Multiple functions

2. **error_test.c**: Program with intentional syntax errors
   - Missing semicolons
   - Missing parentheses/braces
   - Duplicate declarations
   - Tests panic mode recovery

3. **input.c**: Original file with lexical errors
   - Demonstrates lexical error detection
   - Parser halts if lexical errors exist

## Implementation Highlights

### Scope Management
```python
self.current_scope = "Global"  # Default
# When entering main:
self.current_scope = "Main"
# When entering other function:
self.current_scope = function_name
```

### Duplicate Detection
```python
def add_entry(self, lexeme, type_, scope, array_size=""):
    for entry in self.entries:
        if entry.lexeme == lexeme and entry.scope == scope:
            return False  # Duplicate!
    # Add new entry...
```

### Panic Mode Recovery
```python
def panic_mode_recovery(self):
    sync_tokens = [';', '}', '{']
    while self.current_index < len(self.tokens):
        current = self.get_current_token()
        if current and current['token'] in sync_tokens:
            if current['token'] == ';':
                self.get_next_token()
            break
        self.get_next_token()
```

### Expression Parsing with Assignment
```python
def expression(self):
    # Handle assignments at expression level
    current = self.get_current_token()
    next_token = self.peek_token(1)
    
    if next_token and next_token['token'] == '=':
        self.get_next_token()  # ID
        self.get_next_token()  # =
        self.expression()      # RHS
        return
    
    # Regular expression
    self.simple_expression()
```

## Design Decisions

1. **Single Pass**: Combines lexical and syntax analysis for efficiency
2. **Eager Symbol Table**: Builds symbol table during parsing, not as separate pass
3. **Panic Mode**: Recovers from errors to find multiple issues in one run
4. **Scope-based Duplicates**: Allows same name in different scopes
5. **Flexible Grammar**: Supports multiple functions, global variables, and various statement types

## Integration with Phase 1

The syntax analyzer imports and uses the lexical analyzer:
```python
from lexical_analyzer import lexical_analyzer, read_file

# Get tokens from Phase 1
tokens, lexical_errors = lexical_analyzer(source_code)

# Pass to Phase 2
parser = SyntaxAnalyzer(tokens, lexical_errors)
parser.parse()
```

## Error Categories Detected

1. **Lexical Errors** (from Phase 1):
   - Unterminated comments
   - Invalid string literals
   - Undefined symbols

2. **Syntax Errors** (Phase 2):
   - Missing semicolons
   - Missing parentheses/braces
   - Expected tokens not found
   - Unexpected tokens

3. **Semantic Errors** (Phase 2):
   - Duplicate declarations in same scope

## Future Enhancements

Potential additions for future phases:
- Type checking in expressions
- Function call validation (parameter count/types)
- Control flow analysis
- More detailed semantic checks
- Code generation (Phase 3)
- Optimization (Phase 4)

## Conclusion

This implementation provides a robust, error-tolerant parser that:
- ✅ Validates syntax according to grammar rules
- ✅ Generates comprehensive symbol table
- ✅ Detects and reports multiple errors
- ✅ Recovers from errors to continue parsing
- ✅ Provides clear, actionable error messages
- ✅ Integrates seamlessly with Phase 1

The parser serves as a solid foundation for subsequent compiler phases including semantic analysis, intermediate code generation, and code optimization.
