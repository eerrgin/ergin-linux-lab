/*
 * © 2026 Ergin Kaplan — MIT licensed; see ../LICENSE.
 * A small C17 example for argument validation and exit codes.
 */
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    char *end = NULL;
    long value;

    if (argc != 2) {
        fprintf(stderr, "usage: %s INTEGER\\n", argv[0]);
        return 64;
    }

    errno = 0;
    value = strtol(argv[1], &end, 10);
    if (errno == ERANGE || end == argv[1] || *end != '\\0' ||
        value < INT_MIN || value > INT_MAX) {
        fprintf(stderr, "invalid 32-bit integer: %s\\n", argv[1]);
        return 65;
    }

    printf("value=%ld\\n", value);
    printf("double=%lld\\n", (long long)value * 2LL);
    return EXIT_SUCCESS;
}
