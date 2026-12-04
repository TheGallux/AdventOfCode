#!/bin/sh

if [ "$#" -ne 2 ]; then
    echo "Usage: $0 <year> <number_of_days>"
    exit 1
fi

YEAR="$1"
DAYS="$2"

mkdir -p "$YEAR/data" "$YEAR/src"

for i in $(seq 1 "$DAYS"); do
    mkdir -p "$YEAR/data/day$(printf '%02d' "$i")"
done

tree -C --filesfirst -- "$YEAR"
