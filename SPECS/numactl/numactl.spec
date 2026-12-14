# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           numactl
Version:        2.0.19
Release:        %autorelease
Summary:        Library for tuning for Non Uniform Memory Access machines
License:        GPL-2.0-only
URL:            https://github.com/numactl/numactl
#!RemoteAsset:  sha256:f2672a0381cb59196e9c246bf8bcc43d5568bc457700a697f1a1df762b9af884
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz
BuildSystem:    autotools

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make

%patchlist
# https://github.com/numactl/numactl/commit/c371fd39e539a2c8068e5fb6a7fe8b92fd4edbc9
1000-get-weighted-interleave-mask.patch
# https://github.com/numactl/numactl/commit/e5d9db6dbf559790be9773f7f807726207c9a353
1001-free-show-masks.patch
# https://github.com/numactl/numactl/commit/548e9ea464d63ea08e97191db14ba61238e807e6
1002-show-weighted-interleave.patch
# https://github.com/numactl/numactl/commit/278f735ebaa911af00f6f67db3c4beb6efdbc7d3
1003-use-constant-format.patch
# https://github.com/numactl/numactl/commit/6603ccc4f15129d5dba1f08e052bb324f53f5d78
1004-check-sysfs-open.patch
# https://github.com/numactl/numactl/commit/ba844ae7ff1eff78cae0a94a565dafb329e63558
1005-check-weight-read.patch
# https://github.com/numactl/numactl/commit/d19d0b95dc2b4b73616cb830bf2d9e7b590f2e54
1006-fix-random2-timing.patch

%description
Simple NUMA policy support. It consists of a numactl program to run
other programs with a specific NUMA policy.

%package        devel
Summary:        Development package for building Applications that use numa
Requires:       %{name}%{?_isa} = %{version}-%{release}
License:        LGPL-2.1-only and GPL-2.0-only

%description    devel
Provides development headers for numa library calls

%conf -p
autoreconf -fiv

%check -p
# Remove these tests as not fit for OBS environment.
sed -i 's|test/bind_range test/checkaffinity test/checktopology|test/checkaffinity|' Makefile

%files
%doc README.md
%{_bindir}/numactl
%{_bindir}/numademo
%{_bindir}/numastat
%{_bindir}/memhog
%{_bindir}/migspeed
%{_bindir}/migratepages
%{_libdir}/libnuma.so.1.0.0
%{_libdir}/libnuma.so.1
%{_mandir}/man8/*.8*
# Already included this in man-pages package
%exclude %{_mandir}/man2/*.2*

%files devel
%{_libdir}/libnuma.so
%exclude %{_libdir}/libnuma.a
%{_libdir}/pkgconfig/numa.pc
%{_includedir}/numa.h
%{_includedir}/numaif.h
%{_includedir}/numacompat1.h
%{_mandir}/man3/*.3*

%changelog
%autochangelog
