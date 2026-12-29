#!/usr/bin/bash
# Installs the finished set from /set in a clean Fedora 45 container.
#   podman run --rm --security-opt label=disable -v "$PWD/out:/set:ro" \
#       -v "$PWD/check.sh:/check.sh:ro" registry.fedoraproject.org/fedora:45 /check.sh
# This shows that the set installs and Hyprland starts to answer,
# not that a desktop session works.
set -euo pipefail

cat > /etc/yum.repos.d/avola.repo <<'REPO'
[avola]
name=Avola set
baseurl=file:///set
priority=1
gpgcheck=0
REPO

shopt -s nullglob
mapfile -t all < <(rpm -qp --qf '%{NAME}\n' /set/*/*.rpm)
runtime=()
for name in "${all[@]}"; do
    [[ $name == *-devel ]] || runtime+=("$name")
done

# Every installed package of the set must be ours, not Fedora's.
from_set() {
    local name release
    for name in "$@"; do
        release=$(rpm -q --qf '%{RELEASE}' "$name")
        [[ $release == *.avola.* ]] || { echo "$name is not from the set: $release" >&2; exit 1; }
    done
}

# First without the -devel packages, so they cannot hide a missing dependency.
dnf -y install "${runtime[@]}"
from_set "${runtime[@]}"

missing=0
while read -r file; do
    [[ -f $file && ! -L $file ]] || continue
    if ldd "$file" 2>/dev/null | grep 'not found'; then
        echo "missing libraries: $file" >&2
        missing=1
    fi
done < <(rpm -ql "${runtime[@]}")
[[ $missing == 0 ]] || exit 1

Hyprland --version
quickshell --version

dnf -y install "${all[@]}"
from_set "${all[@]}"
