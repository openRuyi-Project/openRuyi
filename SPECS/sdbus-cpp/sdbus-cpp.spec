# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sdbus-cpp
Version:        2.4.0
Release:        %autorelease
Summary:        A C++ D-Bus library for Linux
License:        LGPL-2.1-or-later WITH LGPL-3.0-linking-exception
URL:            https://github.com/Kistler-Group/sdbus-cpp
#!RemoteAsset:  sha256:83aa631f6a51646ef3e7b12bb0d2705ae2059ae96c593d493621f27da46338ec
Source0:        https://github.com/Kistler-Group/sdbus-cpp/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DSDBUSCPP_BUILD_TESTS:BOOL=ON
BuildOption(conf):  -DSDBUSCPP_BUILD_EXAMPLES:BOOL=OFF
BuildOption(conf):  -DSDBUSCPP_BUILD_DOCS:BOOL=ON
# Run unit tests only; integration tests require a running system D-Bus daemon.
BuildOption(check):  -R unit-tests

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(gmock)
BuildRequires:  pkgconfig(libsystemd)

Provides:       %{name}-libs = %{version}-%{release}

%description
sdbus-cpp is a modern C++ D-Bus library for Linux, designed as a lightweight
wrapper around sd-bus, the D-Bus API of systemd.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files, pkg-config file, and CMake configuration
files needed to develop applications that use the sdbus-cpp library.

%install -a
rm -rf %{buildroot}%{_prefix}/tests
rm -rf %{buildroot}%{_sysconfdir}/dbus-1

%files
%doc README.md
%doc %{_docdir}/sdbus-c++
%license COPYING COPYING-LGPL-Exception
# Shared library provided by the main package
%{_libdir}/libsdbus-c++.so.*

%files devel
%{_includedir}/sdbus-c++/
%{_libdir}/libsdbus-c++.so
%{_libdir}/pkgconfig/sdbus-c++.pc
%dir %{_libdir}/cmake/sdbus-c++
%{_libdir}/cmake/sdbus-c++/*

%changelog
%autochangelog
