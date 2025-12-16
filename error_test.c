/*
 * Test file with syntax errors for panic mode recovery
 */

int global_x;
int global_y  // Missing semicolon
int global_z;

int main() {
    int a = 5
    int b = 10;  // Missing semicolon on previous line
    
    int c;
    int c;  // Duplicate declaration
    
    if (a == 5) {
        a = a + 1;
    
    // Missing closing brace for if
    
    while (b > 0 {  // Missing closing parenthesis
        b = b - 1;
    }
    
    return 0;
}
