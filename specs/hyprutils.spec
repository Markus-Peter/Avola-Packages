Name:           hyprutils
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Utility library of the Hypr projects
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprutils
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(pixman-1)

%description
Small C++ library used across the Hypr projects.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(pixman-1)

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
%{_libdir}/libhyprutils.so.%{version}
%{_libdir}/libhyprutils.so.13

%files devel
%{_includedir}/*
%{_libdir}/libhyprutils.so
%{_libdir}/pkgconfig/hyprutils.pc
