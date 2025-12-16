# Lexical Analyzer - Compiler Construction Phase 1

A multi-phase compiler implementation for C programming language, developed as part of compiler construction coursework. This project includes lexical analysis (Phase 1) and syntax analysis with symbol table generation (Phase 2).

## 📋 Table of Contents

- [Overview](#overview)
- [Project Phases](#project-phases)
- [Features](#features)
- [Token Types](#token-types)
- [Installation](#installation)
- [Usage](#usage)
- [Input/Output Examples](#inputoutput-examples)
- [Error Detection](#error-detection)
- [Project Structure](#project-structure)
- [Implementation Details](#implementation-details)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This is a comprehensive compiler implementation that processes C source code through multiple phases:

1. **Phase 1: Lexical Analyzer** - Tokenizes source code and detects lexical errors
2. **Phase 2: Syntax Analyzer** - Validates syntax using recursive descent parsing and generates symbol table

### What is a Compiler?

A compiler translates source code from a high-level programming language into machine code. This project implements the front-end phases of a compiler, which analyze and validate the structure and meaning of the source code.

## 🚀 Project Phases

### Phase 1: Lexical Analyzer ✅
Breaks down C source code into meaningful tokens (keywords, identifiers, operators, etc.). Handles comment removal and detects lexical errors.

**Key Features:**
- Tokenization of C source code
- Single-line (`//`) and multi-line (`/* */`) comment handling
- String and character literal recognition
- Comprehensive error detection

[📖 Phase 1 Details](#phase-1-lexical-analyzer)

### Phase 2: Syntax Analyzer (Parser) ✅
Validates the syntax of tokenized code using a recursive descent parser. Generates a symbol table with scope tracking and duplicate detection.

**Key Features:**
- Recursive descent parsing (top-down)
- Single-pass compilation
- Symbol table generation with scope management
- Panic mode error recovery
- Duplicate declaration detection

[📖 Phase 2 Details](#phase-2-syntax-analyzer)

## ✨ Features

### Phase 1: Lexical Analyzer
- **Tokenization**: Breaks down C source code into meaningful tokens
- **Comment Removal**: Handles both single-line (`//`) and multi-line (`/* */`) comments
- **Error Detection**: Identifies and reports lexical errors with line numbers
- **Multiple Token Types**: Recognizes keywords, operators, delimiters, constants, and identifiers
- **String & Character Literals**: Properly handles string and character constants
- **Preprocessor Support**: Recognizes preprocessor directives
- **Clean Output**: Generates formatted output with tokens and errors
- **Functional Approach**: Implements functional programming paradigm

### Phase 2: Syntax Analyzer
- **Recursive Descent Parser**: Top-down parsing using grammar rules
- **Symbol Table**: Generates comprehensive symbol table with:
  - Variable/function names (lexeme)
  - Data types (int, char, void, Function)
  - Scope tracking (Global, Main, or function name)
  - Array size information
- **Single-Pass Compilation**: Lexical analysis and syntax analysis in one pass
- **Error Recovery**: Panic mode recovery to continue parsing after errors
- **Duplicate Detection**: Identifies duplicate declarations in the same scope
- **Scope Management**: Tracks global and function-level scopes
- **Complete Grammar**: Supports functions, declarations, expressions, control flow

## 🔤 Token Types

The analyzer recognizes the following token types:

### Keywords
```
if, else, while, for, int, float, char, return, void, main, include, define, 
struct, break, continue, switch, case, default, do, goto, sizeof, typedef, 
union, enum, static, extern, const, volatile, register, auto, signed, 
unsigned, long, short, double
```

### Operators
```
+, -, *, /, %, =, ==, !=, <, >, <=, >=, &&, ||, !, &, |, ^, ~, <<, >>, 
++, --, +=, -=, *=, /=, %=, &=, |=, ^=, <<=, >>=
```

### Delimiters
```
;, ,, (, ), {, }, [, ], ., :, ?
```

### Constants
- **Integer Constants**: `123`, `0`, `456`
- **Float Constants**: `3.14`, `0.5`, `2.0`
- **Character Constants**: `'a'`, `'Z'`, `'\n'`
- **String Constants**: `"Hello World"`, `"test"`

### Other
- **Identifiers**: Variable and function names (e.g., `count`, `message`)
- **Preprocessor**: `#` for preprocessor directives

## 🚀 Installation

### Prerequisites

- Python 3.6 or higher

### Setup

1. Clone the repository:
```bash
git clone https://github.com/CS-Fasih/LexicalAnalyzer-CompilerPhase1.git
cd LexicalAnalyzer-CompilerPhase1
```

2. No additional dependencies required! The analyzer uses only Python standard library.

## 💻 Usage

### Phase 1: Lexical Analyzer

1. Prepare your C source code file (e.g., `input.c`)

2. Run the lexical analyzer:
```bash
python3 lexical_analyzer.py
```

3. Enter the input filename when prompted:
```
Enter input file name: input.c
```

4. The analyzer will generate `lexical_output.txt` with tokens and errors

### Phase 2: Syntax Analyzer (Full Compilation)

1. Run the syntax analyzer (includes lexical analysis):
```bash
python3 syntax_analyzer.py [input_file]
```

2. If no file specified, defaults to `input.c`:
```bash
python3 syntax_analyzer.py valid_input.c
```

3. The analyzer will:
   - Run Phase 1 (lexical analysis)
   - Run Phase 2 (syntax analysis)
   - Display symbol table
   - Report any errors found

### Command Line Examples

```bash
# Test with valid input
$ python3 syntax_analyzer.py valid_input.c
✓ Syntax Analysis Complete - No Errors Found!

# Test with errors
$ python3 syntax_analyzer.py error_test.c
Error at line 7: Expected ';' after declaration
Error at line 14: Duplicate variable declaration 'c'
✗ Syntax Analysis Completed with 2 error(s).

# Default input file
$ python3 syntax_analyzer.py
# Uses input.c by default
```

## 📊 Input/Output Examples

### Phase 1: Lexical Analysis

#### Sample Input (`input.c`)

```c
/*
 * This is a multi-line comment
 * to test the lexical analyzer.
*/
int main() {
    int count = 100;
    string message = "Hello World!";
    char grade = 'A';

    if (count = 10) {
        /* A simple comment */
        count = count + 1;
    }

    // The following lines contain errors
    string bad_str = "this string never ends
    char bad_char = 'too_long';
    int invalid_#symbol = 5;
}

/* This comment is never closed.
```

#### Sample Output (`lexical_output.txt`)

```
TOKENS:
----------------------------------------
Token                Lexeme          Line No   
----------------------------------------
int                  KEYWORD         5         
main                 KEYWORD         5         
(                    DELIMITER       5         
)                    DELIMITER       5         
{                    DELIMITER       5         
int                  KEYWORD         6         
count                ID              6         
=                    OPERATOR        6         
100                  INT_CONST       6         
;                    DELIMITER       6         
...

========================================
ERRORS:
----------------------------------------
Line 16: String constant exceeded line
Line 17: Char constant too long
Line 18: Undefined symbol: #
Line 21: Un-terminated comment
```

### Phase 2: Syntax Analysis + Symbol Table

#### Valid Input (`valid_input.c`)

```c
/*
 * Valid C Program for Testing Syntax Analyzer
 */

int global_var = 5;
char status;

int main() {
    int count = 100;
    int numbers[10];
    char grade = 'A';
    
    if (count == 100) {
        count = count + 1;
    }
    
    while (count > 0) {
        count = count - 1;
    }
    
    for (count = 0; count < 10; count = count + 1) {
        numbers[count] = count * 2;
    }
}

int calculate(int x) {
    int result;
    result = x * 2;
    return result;
}
```

#### Output (Successful Compilation)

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

#### Error Detection Example (`error_test.c`)

```c
int global_x;
int global_y  // Missing semicolon
int global_z;

int main() {
    int a = 5
    int b = 10;  // Missing semicolon above
    
    int c;
    int c;  // Duplicate declaration
    
    if (a == 5) {
        a = a + 1;
    // Missing closing brace
    
    while (b > 0 {  // Missing )
        b = b - 1;
    }
}
```

#### Output (With Errors)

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

## ⚠️ Error Detection

The lexical analyzer detects the following types of errors:

| Error Type | Description | Example |
|------------|-------------|---------|
| **Un-terminated Comment** | Multi-line comment not closed | `/* comment` |
| **String Constant Exceeded Line** | String not closed on same line | `"unclosed string` |
| **Char Constant Too Long** | Character constant with multiple characters | `'abc'` |
| **Invalid Character Constant** | Malformed character literal | `'a` |
| **Undefined Symbol** | Unsupported character in code | `@`, `$` |

## 📁 Project Structure

```
LexicalAnalyzer-CompilerPhase1/
│
├── lexical_analyzer.py      # Phase 1: Lexical analyzer implementation
├── syntax_analyzer.py        # Phase 2: Syntax analyzer with symbol table
├── input.c                   # Sample C input with lexical errors
├── valid_input.c             # Valid C program for testing
├── error_test.c              # C program with syntax errors
├── lexical_output.txt        # Generated lexical analysis output
├── README.md                 # Main project documentation
├── PHASE2_GUIDE.md          # Detailed Phase 2 implementation guide
└── QUICKSTART.md            # Quick start and testing guide
```

### File Descriptions

#### Core Implementation Files

- **`lexical_analyzer.py`**: Phase 1 implementation with functions for:
  - File reading
  - Comment removal
  - Tokenization
  - Error detection
  - Output generation

- **`syntax_analyzer.py`**: Phase 2 implementation including:
  - `SyntaxAnalyzer` class with recursive descent parser
  - `SymbolTable` and `SymbolTableEntry` classes
  - Token management methods
  - Grammar rule implementations
  - Error recovery (panic mode)

#### Test Files

- **`input.c`**: Original sample with lexical errors
- **`valid_input.c`**: Valid C code demonstrating:
  - Global variables
  - Multiple functions
  - Arrays, loops, conditionals
  - Function parameters

- **`error_test.c`**: Syntax errors for testing:
  - Missing semicolons
  - Missing parentheses/braces
  - Duplicate declarations

#### Documentation

- **`README.md`**: Complete project overview and usage guide
- **`PHASE2_GUIDE.md`**: In-depth Phase 2 implementation details
- **`QUICKSTART.md`**: Quick start guide for testing the compiler
- **`lexical_output.txt`**: Example output from Phase 1

## 🔧 Implementation Details

### Phase 1: Lexical Analyzer

#### Key Functions

**`read_file(filename: str) -> str`**
Reads the input source file and returns its content.

**`remove_comments(source_code: str) -> Tuple[str, List[Tuple[str, int]]]`**
Removes single-line and multi-line comments from source code. Returns cleaned code and any comment-related errors.

**`tokenize_line(line: str, line_no: int) -> Tuple[List[Dict], List[Tuple[str, int]]]`**
Tokenizes a single line of code. Handles:
- String literals
- Character literals
- Multi-character operators
- Numeric constants
- Identifiers and keywords

**`lexical_analyzer(source_code: str) -> Tuple[List[Dict], List[Tuple[str, int]]]`**
Main analysis function that processes the entire source code.

**`write_output(tokens: List[Dict], errors: List[Tuple[str, int]], output_file: str)`**
Formats and writes tokens and errors to the output file.

#### Algorithm Flow

```
1. Read source code from file
2. Remove all comments (single-line and multi-line)
3. Process each line:
   a. Identify string and character literals
   b. Recognize operators and delimiters
   c. Parse numeric constants
   d. Identify keywords and identifiers
   e. Detect invalid symbols
4. Collect all tokens and errors
5. Generate formatted output
```

### Phase 2: Syntax Analyzer

#### Key Classes

**`SymbolTableEntry`**
Represents a single symbol table entry:
- `lexeme`: Variable/function name
- `type`: Data type or "Function"
- `scope`: Global, Main, or function name
- `array_size`: Size if array

**`SymbolTable`**
Manages the symbol table:
- `add_entry()`: Add entry with duplicate checking
- `display()`: Format and print table

**`SyntaxAnalyzer`**
Main parser with methods for:
- Token management (`get_next_token`, `peek_token`, `match`)
- Error handling (`report_error`, `panic_mode_recovery`)
- Grammar rules (one method per rule)

#### Grammar Rules

```
program -> function_def
function_def -> type_specifier ID ( params ) compound_statement
compound_statement -> { statement_list }
statement -> declaration | expression_statement | if | while | for | return
declaration -> type_specifier init_declarator_list ;
expression -> simple_expression | assignment
```

#### Parsing Algorithm

```
1. Get tokens from Phase 1
2. Check for lexical errors (halt if found)
3. Start recursive descent parsing from program()
4. For each grammar rule:
   a. Match expected tokens
   b. Add symbols to table (check duplicates)
   c. If error: report and recover (panic mode)
   d. Recursively parse sub-rules
5. Display symbol table
6. Report compilation status
```

#### Error Recovery (Panic Mode)

```python
def panic_mode_recovery(self):
    """Skip tokens until synchronization point"""
    sync_tokens = [';', '}', '{']
    while current token not in sync_tokens:
        consume token
    if sync_token is ';':
        consume it
```

#### Symbol Table Management

```python
# Add entry with duplicate check
def add_entry(lexeme, type, scope, array_size=""):
    if exists(lexeme, scope):
        return False  # Duplicate!
    entries.append(new_entry)
    return True

# Scope tracking
current_scope = "Global"
if function_name == "main":
    current_scope = "Main"
else:
    current_scope = function_name
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Potential Enhancements

**Phase 1 Improvements:**
- Add support for more C language features
- Include more detailed error messages
- Add support for C++ tokens
- Handle preprocessor directive expansion

**Phase 2 Improvements:**
- Type checking in expressions
- Function call validation (parameter matching)
- Control flow analysis
- More comprehensive semantic checks
- Warning messages (unused variables, etc.)

**Future Phases:**
- Phase 3: Semantic Analyzer (type checking, scope validation)
- Phase 4: Intermediate Code Generator (three-address code, AST)
- Phase 5: Code Optimizer
- Phase 6: Code Generator (assembly/machine code)

**Additional Features:**
- GUI interface
- Better error messages with suggestions
- Support for more languages
- Abstract Syntax Tree (AST) visualization
- Interactive debugging mode

## 📝 License

This project is developed as part of an academic course in Compiler Construction.

## 👨‍💻 Author

**Muhammad Fasih**
- GitHub: [@CS-Fasih](https://github.com/CS-Fasih)

## 🎓 Academic Context

This compiler construction project demonstrates multiple phases of compilation:

**Phase 1 - Lexical Analysis:**
- Understanding of tokenization principles
- Implementation of finite automata concepts
- Error detection at lexical level
- Functional programming concepts

**Phase 2 - Syntax Analysis:**
- Recursive descent parsing (top-down)
- Grammar rule implementation
- Symbol table construction
- Scope management
- Error recovery strategies (panic mode)
- Single-pass compilation techniques

**Skills Demonstrated:**
- Compiler design principles
- Data structure design (symbol tables)
- Error handling and recovery
- Modular software architecture
- Integration of compiler phases

## 📚 References

- Compilers: Principles, Techniques, and Tools (Dragon Book)
- Modern Compiler Implementation
- C Programming Language Specification

---

**Note**: This is an educational project for learning compiler construction concepts. It may not handle all edge cases of the complete C language specification.
