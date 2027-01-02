#!/usr/bin/bash
# Builds the set into out/ (RPM files and their index).
# Run it as root inside a Fedora 45 container, never on a normal system:
#   podman run --rm --security-opt label=disable -v "$PWD:/work" -w /work \
#       registry.fedoraproject.org/fedora:45 ./build.sh
set -euo pipefail
cd "$(dirname "$0")"

out=$PWD/out
src=$PWD/sources

dnf -y install rpm-build createrepo_c python3 dnf5-plugins

# One line per source: name version url sha256
list=$(python3 -c '
import tomllib
for name, p in tomllib.load(open("versions.toml", "rb")).items():
    print(name, p["version"], p["url"], p["sha256"])
')

# Fetch and check everything before the first build.
rm -rf "$out" "$src"
mkdir -p "$out" "$src"
bad=0
while read -r name version url sha256; do
    file=$src/$name-$version.tar.gz
    curl -fsSL --retry 3 -o "$file" "$url"
    actual=$(sha256sum "$file" | cut -d' ' -f1)
    if [[ $actual != "$sha256" ]]; then
        echo "CHECKSUM MISMATCH $name: expected $sha256, downloaded $actual" >&2
        bad=1
    fi
done <<<"$list"
[[ $bad == 0 ]] || exit 1

# Our own small changes to the sources.
cp patches/*.patch "$src/"

glaze_ver=$(grep '^glaze ' <<<"$list" | cut -d' ' -f2)

# The packages built so far rank above Fedora's.
createrepo_c "$out"
cat > /etc/yum.repos.d/avola.repo <<REPO
[avola]
name=Avola set being built
baseurl=file://$out
priority=1
gpgcheck=0
metadata_expire=0
REPO

while read -r name version _ _; do
    spec=specs/$name.spec
    [[ -f $spec ]] || continue
    defines=(--define "ver $version" --define "glaze_ver $glaze_ver")
    echo "=== $name $version ==="
    dnf -y builddep "${defines[@]}" "$spec"
    rpmbuild -bb "${defines[@]}" \
        --define "_topdir /tmp/rpmbuild" \
        --define "_sourcedir $src" \
        --define "_rpmdir $out" \
        --define "debug_package %{nil}" \
        "$spec"
    createrepo_c --update "$out"
done <<<"$list"
