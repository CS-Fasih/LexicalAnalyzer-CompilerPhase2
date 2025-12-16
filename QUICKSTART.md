# Quick Start Guide - Compiler Construction Project

## 🚀 Quick Test Commands

### Test Phase 1 Only (Lexical Analyzer)
```bash
python3 lexical_analyzer.py
# When prompted, enter: valid_input.c
```

### Test Phase 2 (Full Compilation)
```bash
# Test with valid input
python3 syntax_analyzer.py valid_input.c

# Test with syntax errors
python3 syntax_analyzer.py error_test.c

# Test with lexical errors
python3 syntax_analyzer.py input.c
```

## 📝 Test Files Available

| File | Purpose | Expected Result |
|------|---------|----------------|
| `valid_input.c` | Valid C program | ✅ Compilation successful |
| `error_test.c` | Syntax errors | ❌ Syntax errors detected |
| `input.c` | Lexical errors | ❌ Lexical errors detected |

## 🎯 What Each Phase Does

### Phase 1: Lexical Analyzer
**Input:** C source code (text)  
**Output:** List of tokens + lexical errors  
**Example:** `int main() { }` → `[KEYWORD:int, KEYWORD:main, DELIMITER:(, DELIMITER:), ...]`

### Phase 2: Syntax Analyzer
**Input:** Tokens from Phase 1  
**Output:** Symbol Table + syntax errors  
**Example:** Validates structure, builds symbol table with scopes

## 📊 Expected Output Structure

### Successful Compilation
```
✓ Successfully read input file
Tokens found: X
Lexical errors: 0
✓ Syntax Analysis Complete - No Errors Found!

SYMBOL TABLE
[Table showing all variables and functions with their types and scopes]

✓ COMPILATION SUCCESSFUL
```

### With Errors
```
✓ Successfully read input file
Tokens found: X
Lexical errors: Y (if any)

Error at line Z: [Specific error message]
...
✗ Syntax Analysis Completed with N error(s)

SYMBOL TABLE
[Partial table with symbols found before errors]

✗ COMPILATION FAILED
```

## 🔍 Understanding the Symbol Table

| Column | Meaning | Example |
|--------|---------|---------|
| **Lexeme** | Variable/function name | `count`, `main` |
| **Type** | Data type | `int`, `char`, `Function` |
| **Scope** | Where declared | `Global`, `Main`, `calculate` |
| **Array Size** | Size if array | `10`, `-` (not array) |

## 💡 Common Issues & Solutions

### Issue: "File not found"
**Solution:** Make sure you're in the correct directory
```bash
cd "/home/muhammad-fasih/Downloads/compilar construction"
```

### Issue: "No module named 'lexical_analyzer'"
**Solution:** Ensure both files are in the same directory
```bash
ls -la *.py
# Should show both lexical_analyzer.py and syntax_analyzer.py
```

### Issue: Lexical errors prevent syntax analysis
**Solution:** This is expected behavior! Fix lexical errors first:
- Close all comments
- Close all strings with "
- Use valid C symbols only

## 📚 Documentation Files

- **README.md** - Complete project documentation
- **PHASE2_GUIDE.md** - Detailed Phase 2 implementation
- **QUICKSTART.md** - This file

## 🎓 Understanding Errors

### Lexical Errors (Phase 1)
- Unterminated comments: `/* comment`
- Unclosed strings: `"hello`
- Invalid characters: `@`, `$`, `#` in code
- Invalid char literals: `'abc'`

### Syntax Errors (Phase 2)
- Missing semicolons: `int x = 5`
- Missing parentheses: `if x == 5 {`
- Missing braces: `while (true) x++;`
- Duplicate declarations: `int x; int x;`

### Semantic Errors (Phase 2)
- Duplicate variable in same scope
- (Future: type mismatches, undeclared variables)

## ✅ Verification Checklist

After running the compiler, verify:

1. ✅ Lexical analysis completes without errors
2. ✅ All tokens are correctly identified
3. ✅ Syntax analysis validates the structure
4. ✅ Symbol table contains all declarations
5. ✅ Scopes are correctly assigned
6. ✅ Array sizes are captured
7. ✅ Errors are clearly reported with line numbers
8. ✅ Compilation status is clearly indicated

## 🚀 Next Steps

After Phase 2, future phases could include:
- **Phase 3:** Semantic Analysis (type checking, scope validation)
- **Phase 4:** Intermediate Code Generation (TAC, AST)
- **Phase 5:** Code Optimization
- **Phase 6:** Target Code Generation

## 📞 Need Help?

1. Check README.md for detailed explanations
2. Review PHASE2_GUIDE.md for implementation details
3. Examine the test files to understand expected behavior
4. Verify your input follows C syntax rules

---

**Happy Compiling! 🎉**
