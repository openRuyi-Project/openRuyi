# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global sover 0

Name:           xxhash
Version:        0.8.4
Release:        %autorelease
Summary:        Extremely fast non-cryptographic hash algorithm
License:        BSD-2-Clause AND GPL-2.0-only
URL:            https://cyan4973.github.io/xxHash/
VCS:            git:https://github.com/Cyan4973/xxHash
#!RemoteAsset:  sha256:5738270935e7c3d38a79b3adf7c9692566ce7895a25f67de43ad52ab504acd32
Source0:        https://github.com/Cyan4973/xxHash/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildSystem:    autotools

# Ensure test-tools target respects distro CFLAGS instead of overriding with CFLAGS=-Werror
# Context adapted for 0.8.4 from Bruno Pitrus's downstream patch
Patch2000:      2000-test-respect-cflags.patch

BuildOption(build):  DISPATCH=1
BuildOption(install):  PREFIX=%{_prefix}
BuildOption(install):  BINDIR=%{_bindir}
BuildOption(install):  LIBDIR=%{_libdir}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconfig

%description
xxHash is an extremely fast non-cryptographic hash algorithm, working at RAM
speed limits. It is used in many high-performance applications and libraries.

%package        devel
Summary:        Development files for the xxHash library
License:        BSD-2-Clause
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the headers, pkg-config file, and symbolic links
necessary for developing applications that use the xxHash library.

%conf

%install -a

rm -f %{buildroot}%{_libdir}/libxxhash.a

%files
%license LICENSE
%doc README.md
%{_bindir}/*
%{_mandir}/man1/*
%{_libdir}/libxxhash.so.%{sover}
%{_libdir}/libxxhash.so.%{sover}.*

%files devel
%{_includedir}/*.h
%{_libdir}/libxxhash.so
%{_libdir}/pkgconfig/libxxhash.pc

%changelog
%autochangelog
