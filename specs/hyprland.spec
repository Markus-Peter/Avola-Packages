Name:           hyprland
Version:        %{ver}
Release:        2.avola%{?dist}
Summary:        Dynamic tiling Wayland compositor
# glaze (MIT) is compiled in.
License:        BSD-3-Clause AND MIT
URL:            https://github.com/hyprwm/Hyprland
# The release archive, which includes the version information.
Source0:        %{name}-%{version}.tar.gz
Source1:        glaze-%{glaze_ver}.tar.gz
# The minimize button inside a program: Hyprland gets the request and drops it.
# If this no longer fits a new version, leave it out: only that button stops working.
Patch0:         hyprland-minimize-button.patch

# Upstream turns link-time optimisation off, because it breaks plugins.
%global _lto_cflags %{nil}

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  python3
BuildRequires:  systemd-rpm-macros
BuildRequires:  glslang-devel
BuildRequires:  udis86-devel
BuildRequires:  hyprwayland-scanner-devel >= 0.3.10
BuildRequires:  pkgconfig(aquamarine) >= 0.15.0
BuildRequires:  pkgconfig(hyprcursor) >= 0.1.7
BuildRequires:  pkgconfig(hyprgraphics) >= 0.5.1
BuildRequires:  pkgconfig(hyprland-protocols) >= 0.8.0
BuildRequires:  pkgconfig(hyprlang) >= 0.6.7
BuildRequires:  pkgconfig(hyprutils) >= 0.14.3
BuildRequires:  pkgconfig(hyprwire)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libcanberra)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libeis-1.0)
BuildRequires:  pkgconfig(libinput) >= 1.29
BuildRequires:  pkgconfig(lua) >= 5.5
BuildRequires:  pkgconfig(muparser)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(re2)
BuildRequires:  pkgconfig(readline)
BuildRequires:  pkgconfig(uuid)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.49
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-server) >= 1.22.91
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-composite)
BuildRequires:  pkgconfig(xcb-errors)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-render)
BuildRequires:  pkgconfig(xcb-res)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xkbcommon) >= 1.11.0

# Programs and drivers that are not found by the library check.
Requires:       mesa-dri-drivers%{?_isa}
Requires:       xorg-x11-server-Xwayland%{?_isa}

%description
Hyprland is a dynamic tiling Wayland compositor.

%package devel
Summary:        Headers for Hyprland plugins
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(lua) >= 5.5
Requires:       pkgconfig(pango)
Requires:       pkgconfig(pixman-1)

%description devel
Headers needed to build Hyprland plugins.

%prep
%autosetup -n hyprland-source -a1 -p1
cp glaze-%{glaze_ver}/LICENSE LICENSE.glaze

%build
# NO_UWSM: no login entry for uwsm, which the system does not have.
# NO_HYPRPM: no plugin manager; plugins are built here.
# FETCHCONTENT: use the checked glaze archive and download nothing.
%cmake -GNinja \
    -DNO_UWSM=ON \
    -DNO_HYPRPM=ON \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
    -DFETCHCONTENT_SOURCE_DIR_GLAZE="$PWD/glaze-%{glaze_ver}"
%cmake_build

%install
%cmake_install
# Upstream installs the user unit below the library directory.
mkdir -p %{buildroot}%{_userunitdir}
mv %{buildroot}%{_libdir}/systemd/user/hyprland-session.target %{buildroot}%{_userunitdir}/

%files
%license LICENSE LICENSE.glaze
%{_bindir}/Hyprland
%{_bindir}/hyprland
%{_bindir}/hyprctl
%{_bindir}/start-hyprland
%{_datadir}/hypr/
%{_datadir}/wayland-sessions/hyprland.desktop
%{_datadir}/xdg-desktop-portal/hyprland-portals.conf
%{_mandir}/man1/Hyprland.1*
%{_mandir}/man1/hyprctl.1*
%{_userunitdir}/hyprland-session.target

%files devel
%{_includedir}/hyprland/
%{_datadir}/pkgconfig/hyprland.pc
