Name:           quickshell
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Toolkit for building desktop shells with QtQuick
License:        LGPL-3.0-only AND GPL-3.0-only
URL:            https://quickshell.org
# The project's GitHub mirror.
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  spirv-tools
BuildRequires:  cli11-devel
BuildRequires:  qt6-rpm-macros
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtdeclarative-private-devel
BuildRequires:  qt6-qtshadertools-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  vulkan-headers
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(jemalloc)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pam-devel
BuildRequires:  pkgconfig(polkit-agent-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(xcb)

# Uses private parts of Qt: it must run on the Qt it was built with.
%{?_qt6_version:Requires: qt6-qtbase%{?_isa} = %{_qt6_version}}
%{?_qt6_version:Requires: qt6-qtdeclarative%{?_isa} = %{_qt6_version}}
# Without it SVG pictures and icons stay empty.
Requires:       qt6-qtsvg%{?_isa}

%description
Quickshell draws bars, docks, menus and other desktop parts written in QML.

%prep
%autosetup

%build
# CRASH_HANDLER: needs cpptrace, which Fedora lacks.
%cmake -GNinja \
    -DDISTRIBUTOR="Avola Starhaven" \
    -DCRASH_HANDLER=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE LICENSE-GPL
%{_bindir}/quickshell
%{_bindir}/qs
%{_datadir}/applications/org.quickshell.desktop
%{_datadir}/icons/hicolor/scalable/apps/org.quickshell.svg
