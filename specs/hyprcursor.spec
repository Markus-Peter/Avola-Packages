Name:           hyprcursor
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Cursor library and tool of Hyprland
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprcursor
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(hyprlang)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libzip)
BuildRequires:  pkgconfig(tomlplusplus)

%description
Library and tool for the Hyprland cursor format.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(cairo)

%description devel
Development files for %{name}.

%prep
%autosetup

%build
%cmake -GNinja
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%{_bindir}/hyprcursor-util
%{_libdir}/libhyprcursor.so.%{version}
%{_libdir}/libhyprcursor.so.0

%files devel
%{_includedir}/*
%{_libdir}/libhyprcursor.so
%{_libdir}/pkgconfig/hyprcursor.pc
