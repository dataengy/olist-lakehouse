#!/usr/bin/env bash
# Build the core on a throwaway ClickHouse through dagster-clickhouse, with the full dataset, and run the setup's tests.
# Usage: bash core_on_clickhouse.sh <core clone> <dagster-clickhouse clone> <folder with the CSV files> [query]
# Takes the commits checked out in both clones and changes nothing in them. Needs docker and uv.
set -euo pipefail
[ $# -ge 3 ] || { sed -n 2,4p "$0" >&2; exit 2; }
core=$(cd "$1" && pwd) setup=$(cd "$2" && pwd) data=$(cd "$3" && pwd)
work=$(mktemp -d) name=olist-corecheck-$$
trap 'docker rm -f -v "$name" >/dev/null 2>&1 || true; rm -rf "$work"' EXIT

git clone -q "$setup" "$work/setup"
cd "$work/setup"
rmdir core
git clone -q "$core" core
echo "core: $(git -C core log --oneline -1); setup: $(git log --oneline -1)"

put() { sed "s|^$1=.*|$1=$2|" .env > .env.new && mv .env.new .env; }
cp .env.template .env
version=$(sed -n 's/^CLICKHOUSE_VERSION=//p' .env) user=$(sed -n 's/^CLICKHOUSE_USER=//p' .env)
password=$(openssl rand -hex 16)
docker run -d --name "$name" --memory 3g --ulimit nofile=262144:262144 -p 127.0.0.1::8123 \
  -e CLICKHOUSE_USER="$user" -e CLICKHOUSE_PASSWORD="$password" "clickhouse/clickhouse-server:$version" >/dev/null
put COMPOSE_PROFILES ch  # the CSV files go straight to ClickHouse: no Postgres, no stream
put OLIST_DATA_DIR "$data"
put CLICKHOUSE_HOST 127.0.0.1
put CLICKHOUSE_HTTP_PORT "$(docker port "$name" 8123 | head -1 | sed 's/.*://')"
put CLICKHOUSE_PASSWORD "$password"
unset VIRTUAL_ENV
set -a; . ./.env; set +a
export DAGSTER_HOME="$work/dagster"
mkdir "$DAGSTER_HOME"
uv sync -q
uv run dbt deps --project-dir dbt --quiet
uv run dbt parse --project-dir dbt --profiles-dir dbt --quiet

query() { docker exec "$name" clickhouse-client --user "$user" --password "$password" -q "$1"; }
for _ in $(seq 60); do query "create database if not exists $CLICKHOUSE_DATABASE" 2>/dev/null && break; sleep 1; done
uv run pytest -q > "$work/tests.log" 2>&1 & tests=$!
failed=0
uv run python -m olist_dagster.definitions > "$work/build.log" 2>&1 || { failed=1; tail -30 "$work/build.log"; }
grep -E "Done\. PASS" "$work/build.log" || true
wait "$tests" || { failed=1; tail -30 "$work/tests.log"; }
tail -1 "$work/tests.log"
[ -z "${4:-}" ] || query "$4"
exit "$failed"
