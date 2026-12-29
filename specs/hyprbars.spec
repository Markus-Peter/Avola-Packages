Name:           hyprbars
# The Hyprland version it is built for. The two change together.
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Title bar plugin for Hyprland
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprland-plugins
# Commit 2e03a09a, which the plugin authors pin to Hyprland 0.57.2.
%global commit 2e03a09a92ba8b0adcd2840a69d84ffc2174b886
Source0:        %{name}-%{version}.tar.gz

# Plugins must be built the same way as Hyprland.
%global _lto_cflags %{nil}

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  hyprland-devel = %{version}
BuildRequires:  pkgconfig(aquamarine)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(hyprcursor)
BuildRequires:  pkgconfig(hyprgraphics)
BuildRequires:  pkgconfig(hyprlang)
BuildRequires:  pkgconfig(hyprutils)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(xkbcommon)

Requires:       hyprland%{?_isa} = %{version}

%description
Draws a title bar with buttons on windows. Off unless a setting loads it.

%prep
%autosetup -n hyprland-plugins-%{commit}

%build
cd hyprbars
%cmake -GNinja
%cmake_build

%install
# The project's install rule names no place, so the file is put there by hand.
install -Dpm0755 hyprbars/%{_vpath_builddir}/libhyprbars.so \
    %{buildroot}%{_libdir}/hyprland/libhyprbars.so

%files
%license LICENSE
%{_libdir}/hyprland/libhyprbars.so
