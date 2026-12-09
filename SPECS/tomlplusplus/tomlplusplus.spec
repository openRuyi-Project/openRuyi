# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kiritake Kumi <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tomlplusplus
Version:        3.5.1
Release:        %autorelease
Summary:        TOML parser and serializer for C++
License:        MIT
URL:            https://github.com/marzer/tomlplusplus
#!RemoteAsset:  sha256:4821c769370a6489b6a37814f16f3769eee0f2e733a5c129d5d99e2515a95c2b
Source0:        https://github.com/marzer/tomlplusplus/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Dbuild_lib=true
BuildOption(conf):  -Dbuild_tests=true
BuildOption(conf):  -Dregenerate=false
BuildOption(conf):  -Duse_vendored_libs=false

BuildRequires:  cmake
BuildRequires:  glibc-locale
BuildRequires:  meson
BuildRequires:  pkgconfig(catch2) >= 3.0.0

%description
toml++ is a C++ library for parsing, editing, and serializing TOML
configuration files.

%package        devel
Summary:        Development files for toml++
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers, a linker symlink, and pkg-config and CMake metadata for developing
applications with toml++.

%files
%doc README.md
%license LICENSE
%{_libdir}/libtomlplusplus.so.3*

%files devel
%{_includedir}/toml++/
%{_libdir}/cmake/tomlplusplus/
%{_libdir}/libtomlplusplus.so
%{_libdir}/pkgconfig/tomlplusplus.pc

%changelog
%autochangelog
