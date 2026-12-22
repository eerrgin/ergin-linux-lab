CC ?= cc
CFLAGS ?= -std=c17 -Wall -Wextra -Wpedantic -Wconversion -O0 -g
TARGET := arg-parse

.PHONY: all test clean

all: $(TARGET)

$(TARGET): arg-parse.c
	$(CC) $(CFLAGS) -o $@ $<

test: $(TARGET)
	./$(TARGET) 42
	! ./$(TARGET) invalid

clean:
	rm -f -- $(TARGET)
