# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libsodium
Version:        1.0.22
Release:        %autorelease
Summary:        Portable NaCl-based crypto library
License:        ISC
URL:            https://github.com/jedisct1/libsodium
#!RemoteAsset:  sha256:adbdd8f16149e81ac6078a03aca6fc03b592b89ef7b5ed83841c086191be3349
Source:         https://download.libsodium.org/libsodium/releases/%{name}-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --disable-static
BuildOption(conf):  --disable-silent-rules

BuildRequires:  gcc

%description
Sodium is a portable, cross-compilable, installable, packageable fork of NaCl,
a new easy-to-use high-speed software library for network communication,
encryption, decryption, signatures, etc.

%package        devel
Summary:        Development files for the libsodium crypto library
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains all necessary include files and libraries needed
to compile and develop applications that use libsodium.

%files
%license LICENSE
%{_libdir}/libsodium.so.26*

%files devel
%doc AUTHORS ChangeLog README.markdown THANKS
%{_includedir}/sodium.h
%{_includedir}/sodium
%{_libdir}/libsodium.so
%{_libdir}/pkgconfig/libsodium.pc

%changelog
%autochangelog
