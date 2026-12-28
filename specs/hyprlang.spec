Name:           hyprlang
Version:        %{ver}
Release:        1.avola%{?dist}
Summary:        Settings file library of the Hypr projects
License:        LGPL-3.0-only
URL:            https://github.com/hyprwm/hyprlang
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(hyprutils) >= 0.7.1

%description
Library that reads the Hypr settings file language.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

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
%{_libdir}/libhyprlang.so.%{version}
%{_libdir}/libhyprlang.so.2

%files devel
%{_includedir}/*
%{_libdir}/libhyprlang.so
%{_libdir}/pkgconfig/hyprlang.pc
