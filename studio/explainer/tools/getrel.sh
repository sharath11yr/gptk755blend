# getrel.sh <tag> <dir> <name>...   download files of a release over the REST API
T=$1; D=$2; shift 2; mkdir -p $D
gh api repos/sharath11yr/gptk755blend/releases/tags/$T -q '.assets[]|[.id,.name]|@tsv' > $D/.assets || exit 1
for n in "$@"; do id=$(awk -F'\t' -v n="$n" '$2==n{print $1}' $D/.assets); [ -n "$id" ] && gh api -H "Accept: application/octet-stream" repos/sharath11yr/gptk755blend/releases/assets/$id > "$D/$n" || echo "no $n"; done
