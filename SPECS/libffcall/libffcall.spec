# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Parallel compilation of this package will fail.
%global _smp_mflags -j1

Name:           libffcall
Version:        2.6
Release:        %autorelease
Summary:        Foreign function calls from interpreters
License:        GPL-2.0-or-later
URL:            https://www.gnu.org/software/libffcall/
VCS:            git:https://git.savannah.gnu.org/git/libffcall.git
#!RemoteAsset:  sha256:7e3951d642a1884adaf7f15c60df1bf8fbde686daa9fa69df1a514471b8cff39
Source0:        https://ftpmirror.gnu.org/gnu/libffcall/libffcall-%{version}.tar.gz
#!RemoteAsset:  sha256:d8b7e93530891dbac8279586c75cbaeba42552e2f41bbf2686b9482b7abf5454
Source1:        https://ftpmirror.gnu.org/gnu/libffcall/libffcall-%{version}.tar.gz.sig
BuildSystem:    autotools

BuildOption(conf):  --disable-static

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make

%description
GNU Libffcall is a collection of libraries that can be used to build
foreign function call interfaces in embedded interpreters.

%package        devel
Summary:        Development files for the libffcall library
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the C++ header files, libraries, and build system files
needed to develop applications that use the libffcall library.

%install -a
find %{buildroot} -type f -name "*.a" -delete

%files
%license COPYING
%doc README
%{_libdir}/lib*.so.*

%files devel
%{_includedir}/*.h
%{_libdir}/lib*.so
%{_mandir}/man3/*.3.*
%{_datadir}/html/*.html

%changelog
%autochangelog
