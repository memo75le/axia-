#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    const char *code = "MP01";
    int valid = strlen(code) == 4 && code[0] == 'M' && code[1] == 'P'
        && isdigit((unsigned char)code[2]) && isdigit((unsigned char)code[3]);
    printf("C: %s engineering-only=%d\n", code, valid);
    return valid ? 0 : 1;
}
