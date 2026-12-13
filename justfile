run:
  uv run app

shell:
  uv run flask shell

db-migrate table:
  uv run flask db migrate -m "{{ table }} table"

db-upgrade:
  uv run flask db upgrade
