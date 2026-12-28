Name:           hyprland-protocols
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Wayland protocol files of Hyprland
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprland-protocols
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc

%description
Wayland protocol files of Hyprland.

%package devel
Summary:        Wayland protocol files of Hyprland

%description devel
Wayland protocol files of Hyprland

%prep
%autosetup

%build
%cmake -GNinja
%cmake_build

%install
%cmake_install

%files devel
%license LICENSE
%{_datadir}/hyprland-protocols/
%{_datadir}/pkgconfig/hyprland-protocols.pc
