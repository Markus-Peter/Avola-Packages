Name:           hyprwayland-scanner
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Wayland scanner for Hyprland projects
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprwayland-scanner
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(pugixml)

%description
Generates C++ code from Wayland protocol files.

%package devel
Summary:        Wayland scanner for Hyprland projects (build tool)

%description devel
Wayland scanner for Hyprland projects (build tool)

%prep
%autosetup

%build
%cmake -GNinja
%cmake_build

%install
%cmake_install

%files devel
%license LICENSE
%{_bindir}/hyprwayland-scanner
%{_libdir}/pkgconfig/hyprwayland-scanner.pc
%{_libdir}/cmake/hyprwayland-scanner/
