# Web version of FiSi_GUI as a static site behind nginx.
# Build from the repository root:  docker build -f deploy/web/Dockerfile -t fisi-web .
# The context is limited by deploy/web/Dockerfile.dockerignore to the GUI and the skill.

FROM python:3.14-alpine AS build
WORKDIR /src
COPY facharbeit/gui facharbeit/gui
COPY facharbeit/abschlussarbeit facharbeit/abschlussarbeit
# Downloads Pyodide and pdf.js from registry.npmjs.org and checks both against pinned SHA-512 sums.
RUN python3 facharbeit/gui/build_web.py --out /site

# Official image built to run as an unprivileged user (uid 101, port 8080, pid in /tmp).
FROM nginxinc/nginx-unprivileged:1.31-alpine
COPY deploy/web/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /site /usr/share/nginx/html
EXPOSE 8080
