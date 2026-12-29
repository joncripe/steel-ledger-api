set -euo pipefail

percent=$(jq '.totals.percent_covered * 10 | round / 10' coverage.json)

mkdir -p .metrics
cat > .metrics/coverage.json <<END
{
  "title": "Coverage",
  "description": "How much of the app's code the tests run.",
  "unit": "%",
  "date": "$(date -u +%F)",
  "value": $percent
}
END
