# The published set: only the RPM files and their index. Build context: out/
FROM scratch
LABEL org.opencontainers.image.source="https://github.com/Markus-Peter/Avola-Packages"
LABEL org.opencontainers.image.description="Avola Starhaven package set for Fedora 45"
COPY . /
