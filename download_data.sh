#!/bin/sh
# Download the fixed Clickstream release used by the project.
set -eu

if [ "$#" -gt 1 ]; then
    printf 'Usage: sh download_data.sh [destination.tsv.gz]\n' >&2
    exit 2
fi

destination=${1:-../clickstream-enwiki-2026-10.tsv.gz}
url=https://dumps.wikimedia.org/other/clickstream/2026-10/clickstream-enwiki-2026-10.tsv.gz
if [ -f "$destination" ]; then
    printf 'Using existing Clickstream file at %s\n' "$destination"
    exit 0
fi
if [ -e "$destination" ] || [ -L "$destination" ]; then
    printf 'Choose a destination file, such as %s\n' '../clickstream-enwiki-2026-10.tsv.gz' >&2
    exit 1
fi

temporary_file=$(mktemp "${destination}.part.XXXXXX")
trap 'rm -f -- "$temporary_file"' EXIT
trap 'exit 1' HUP INT TERM

curl --fail --location --silent --show-error --retry 2 --output "$temporary_file" "$url"
mv -n -- "$temporary_file" "$destination"
printf 'Clickstream file available at %s\n' "$destination"
