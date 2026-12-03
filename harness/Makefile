# QuantGuard — Measurement Harness
# Paper v0.1.0, Section 5

CC      ?= gcc
CFLAGS  ?= -O2 -Wall -Wextra -std=c11
LDFLAGS ?= -lssl -lcrypto

TARGET  = tls13_handshake_bench
SRC     = tls13_handshake_bench.c

.PHONY: all clean run help

all: $(TARGET)

$(TARGET): $(SRC)
	$(CC) $(CFLAGS) -o $@ $< $(LDFLAGS)

clean:
	rm -f $(TARGET) *.o

run: $(TARGET)
	./$(TARGET)

help:
	@echo "Targets:"
	@echo "  all    - build harness (default)"
	@echo "  clean  - remove binaries"
	@echo "  run    - run harness with defaults"
