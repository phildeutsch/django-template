# Django template

## Compile SASS
sass app/static/around/src/scss/theme.scss static/css/theme_01.css

## Start postgres on localhost
docker run --name postgres-container \
  -e POSTGRES_DB=template \
  -e POSTGRES_USER=username \
  -e POSTGRES_PASSWORD=pwd \
  -p 5432:5432 \
  -v postgres-data:/var/lib/postgresql/data \
  -d postgres:15