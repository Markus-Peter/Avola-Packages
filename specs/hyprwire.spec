Name:           hyprwire
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Message library of the Hypr projects
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprwire
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(hyprutils) >= 0.9.0
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(pugixml)

%description
Library for the Hyprwire protocol, used by hyprctl.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(hyprutils)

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
%{_libdir}/libhyprwire.so.%{version}
%{_libdir}/libhyprwire.so.3

%files devel
%{_bindir}/hyprwire-scanner
%{_includedir}/*
%{_libdir}/libhyprwire.so
%{_libdir}/pkgconfig/hyprwire.pc
%{_libdir}/pkgconfig/hyprwire-scanner.pc
%{_libdir}/cmake/hyprwire-scanner/
