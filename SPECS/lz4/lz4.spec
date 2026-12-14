# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Keep the target CPU flags when make rebuilds the CLI during installation.
%global lz4_flags CFLAGS="%{build_cflags}" LDFLAGS="%{build_ldflags}"

Name:           lz4
Version:        1.11.1
Release:        %autorelease
Summary:        Hash-based Predictive Lempel–Ziv compressor
License:        BSD-2-Clause AND GPL-2.0-or-later
URL:            https://lz4.github.io/lz4/
VCS:            git:https://github.com/lz4/lz4
#!RemoteAsset:  sha256:683fed08a844ad012196381e40badf80c0bbe4962959761416d41c9e67d77ec7
Source:         https://github.com/lz4/lz4/releases/download/v%{version}/lz4-%{version}.tar.gz
BuildSystem:    autotools

Patch0:         lz4-export.diff
# https://github.com/lz4/lz4/commit/48ec72d712061a4710698fb2a7be59bd4697eb80
Patch1:         0001-fail-on-multiple-errors.patch
# https://github.com/lz4/lz4/commit/afebcee2c09c453951237f04f03475f53cf95de6
Patch2:         0002-report-list-write-errors.patch

BuildOption(build):  PREFIX=%{_prefix} %{lz4_flags}
BuildOption(install):  PREFIX=%{_prefix} LIBDIR=%{_libdir} %{lz4_flags}
BuildOption(check):  %{lz4_flags}

BuildRequires:  pkgconfig
BuildRequires:  make

%description
LZ4 is a lossless data compression algorithm that is focused on
compression and decompression speed. It belongs to the LZ77
(Lempel–Ziv) family of byte-oriented compression schemes. It is a
LZP2 fork and provides better compression ratio for text files.

This subpackage provides a GPL command-line utility to make use of
the LZ4 algorithm.

%package        devel
Summary:        Development files for the LZ4 compressor
License:        BSD-2-Clause
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
LZ4 is a lossless data compression algorithm that is focused on
compression and decompression speed. It belongs to the LZ77
(Lempel–Ziv) family of byte-oriented compression schemes. It is a

This subpackage contains libraries and header files for developing
applications that want to make use of liblz4.

%package        static
Summary:        Static version of %{name} library
License:        BSD-2-Clause
Requires:       %{name}-devel = %{version}-%{release}

%description    static
Static library for the %{name} library

# no configure script
%conf

%files
%license lib/LICENSE programs/COPYING
%_bindir/lz4*
%_bindir/unlz4
%_mandir/man1/*.1*
%{_libdir}/liblz4.so.1*

%files devel
%{_includedir}/lz4*.h
%{_libdir}/liblz4.so
%{_libdir}/pkgconfig/liblz4.pc

%files static
%{_libdir}/liblz4.a

%changelog
%autochangelog
