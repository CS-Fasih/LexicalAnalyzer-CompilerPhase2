/*
 * Valid C Program for Testing Syntax Analyzer
 * Tests: functions, declarations, statements, control flow
 */

int global_var = 5;
char status;

// Main function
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

// Helper function
int calculate(int x) {
    int result;
    result = x * 2;
    return result;
}
