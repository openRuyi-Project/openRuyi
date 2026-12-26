# SPDX-FileCopyrightText: (C) 2025, 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025, 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           glog
Version:        0.7.1
Release:        %autorelease
Summary:        A C++ application logging library
License:        BSD-3-Clause
URL:            https://github.com/google/glog
#!RemoteAsset:  sha256:00e4a87e87b7e7612f519a41e491f16623b12423620006f59f5688bfd8d13b08
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
BuildSystem:    cmake

# Drain stdin in EmailLogging tests to avoid SIGPIPE/EPIPE races with /usr/bin/true.
Patch2000:      2000-Drain-stdin-in-EmailLogging-tests-to-avoid-SIGPIPE-r.patch

BuildOption(conf):  -DBUILD_SHARED_LIBS=ON
%ifarch riscv64
# TODO: We need to add ucontext/mcontext support for riscv64
BuildOption(check):  --output-on-failure -E "(logging|stacktrace|symbolize)"
%else
BuildOption(check):  --output-on-failure -E stacktrace
%endif

BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(gflags)
BuildRequires:  cmake
BuildRequires:  make

%description
Google glog is a library that implements application-level
logging. This library provides logging APIs based on C++-style
streams and various helper macros.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%files
%doc ChangeLog README.rst
%license COPYING
%{_libdir}/libglog.so.*

%files devel
%{_libdir}/libglog.so
%{_libdir}/cmake/glog/
%dir %{_includedir}/glog
%{_includedir}/glog/*

%changelog
%autochangelog
