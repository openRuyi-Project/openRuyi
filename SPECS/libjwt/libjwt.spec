# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libjwt
Version:        3.8.0
Release:        %autorelease
Summary:        A Javascript Web Token library in C
License:        MPL-2.0
URL:            https://github.com/benmcollins/libjwt
#!RemoteAsset:  sha256:47997a95451017efc17fe7ae1b348fc1afda125eb228bbb6d1c2ee8248ec8c28
Source:         https://github.com/benmcollins/libjwt/releases/download/v%{version}/libjwt-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_SHARED_LIBS:BOOL=ON
BuildOption(conf):  -DBUILD_STATIC_LIBS:BOOL=OFF
BuildOption(conf):  -DBUILD_EXAMPLES:BOOL=OFF

BuildRequires:  cmake
BuildRequires:  pkgconfig(jansson)
BuildRequires:  make
BuildRequires:  pkgconfig(openssl)

%description
A Javascript Web Token library in C. libjwt provides a simple API for creating,
signing, and verifying JWTs.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains libraries and header files for developing applications
that use the libjwt library.

%install -a
find %{buildroot} -type f -name "*.a" -delete -print

%files
%license LICENSE
%doc %{_docdir}
%doc README.md
%{_bindir}/jwe-decrypt
%{_bindir}/jwe-encrypt
%{_bindir}/jwk2key
%{_bindir}/jwt-generate
%{_bindir}/jwt-verify
%{_bindir}/key2jwk
%{_libdir}/libjwt.so.*
%{_mandir}/man1/jwe-decrypt.1.gz
%{_mandir}/man1/jwe-encrypt.1.gz
%{_mandir}/man1/jwk2key.1*
%{_mandir}/man1/jwt-generate.1*
%{_mandir}/man1/jwt-verify.1*
%{_mandir}/man1/key2jwk.1*

%files devel
%{_includedir}/jwt.h
%{_includedir}/jwt_export.h
%{_libdir}/libjwt.so
%{_libdir}/pkgconfig/libjwt.pc
%{_libdir}/cmake/LibJWT/

%changelog
%autochangelog
