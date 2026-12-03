CC = gcc
TARGET = aoc

SRCS = runner.c
OBJS = $(SRCS:.c=.o)

CFLAGS = -std=c99 -pedantic -Werror -Wall -Wextra -Wvla

all: build

build: $(OBJS)
	$(CC) $^ -o $(TARGET)

debug: CFLAGS += -g -fsanitize=address
debug: LDFLAGS += -fsanitize=address
debug: $(OBJS)
	$(CC) $(LDFLAGS) $^ -o $(TARGET)

clean:
	rm -rf $(OBJS) $(TARGET)

.PHONY: all clean debug
