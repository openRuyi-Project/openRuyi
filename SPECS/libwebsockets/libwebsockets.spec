# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: purofle <yuguo.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libwebsockets
Version:        5.1.0
Release:        %autorelease
Summary:        A lightweight C library for Websockets
License:        LGPL-2.1-or-later and LicenseRef-openRuyi-Public-Domain and BSD-3-Clause and MIT and Zlib and OFL-1.1
URL:            https://libwebsockets.org
VCS:            git:https://github.com/warmcat/libwebsockets
#!RemoteAsset:  sha256:9acbba00aaa9e6178ae09c6f920d95449b527c1417e81d2cdd4103bc6d64d13f
Source0:        https://github.com/warmcat/libwebsockets/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    cmake

# OpenSSL 4 returns a const public-key pointer from X509_get_X509_PUBKEY().
Patch2000:      2000-openssl4-const-certificate-accessors.patch

BuildOption(conf):  -DLWS_WITH_HTTP2:BOOL=ON
BuildOption(conf):  -DLWS_WITH_HTTP3:BOOL=OFF
BuildOption(conf):  -DLWS_IPV6:BOOL=ON
BuildOption(conf):  -DLWS_WITH_ZIP_FOPS:BOOL=ON
BuildOption(conf):  -DLWS_WITH_SOCKS5:BOOL=ON
BuildOption(conf):  -DLWS_WITH_RANGES:BOOL=ON
BuildOption(conf):  -DLWS_WITH_ACME:BOOL=ON
BuildOption(conf):  -DLWS_WITH_LIBUV:BOOL=OFF
BuildOption(conf):  -DLWS_WITH_LIBEV:BOOL=OFF
BuildOption(conf):  -DLWS_WITH_LIBEVENT:BOOL=OFF
BuildOption(conf):  -DLWS_WITH_FTS:BOOL=ON
BuildOption(conf):  -DLWS_WITH_THREADPOOL:BOOL=ON
BuildOption(conf):  -DLWS_UNIX_SOCK:BOOL=ON
BuildOption(conf):  -DLWS_WITH_HTTP_PROXY:BOOL=ON
BuildOption(conf):  -DLWS_WITH_DISKCACHE:BOOL=ON
BuildOption(conf):  -DLWS_WITH_LWSAC:BOOL=ON
BuildOption(conf):  -DLWS_LINK_TESTAPPS_DYNAMIC:BOOL=ON
BuildOption(conf):  -DLWS_WITHOUT_BUILTIN_GETIFADDRS:BOOL=ON
BuildOption(conf):  -DLWS_USE_BUNDLED_ZLIB:BOOL=OFF
BuildOption(conf):  -DLWS_WITHOUT_BUILTIN_SHA1:BOOL=ON
BuildOption(conf):  -DLWS_WITH_STATIC:BOOL=OFF
BuildOption(conf):  -DLWS_WITHOUT_CLIENT:BOOL=OFF
BuildOption(conf):  -DLWS_WITHOUT_SERVER:BOOL=OFF
BuildOption(conf):  -DLWS_WITHOUT_TESTAPPS:BOOL=ON
BuildOption(conf):  -DLWS_WITHOUT_TEST_SERVER:BOOL=ON
BuildOption(conf):  -DLWS_WITHOUT_TEST_SERVER_EXTPOLL:BOOL=ON
BuildOption(conf):  -DLWS_WITHOUT_TEST_PING:BOOL=ON
BuildOption(conf):  -DLWS_WITHOUT_TEST_CLIENT:BOOL=ON
BuildOption(conf):  -DLWS_WITHOUT_EXTENSIONS:BOOL=OFF
BuildOption(conf):  -DCMAKE_POLICY_VERSION_MINIMUM:STRING=3.5

BuildRequires:  cmake
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libev)
BuildRequires:  gcc
BuildRequires:  gcc-c++

%description
Libwebsockets (LWS) is a flexible, lightweight pure C library for implementing modern
network protocols easily with a tiny footprint, using a nonblocking event loop.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files and development libraries needed to
develop applications that use libwebsockets.

%files
%doc README.md READMEs/
%license LICENSE
%{_datadir}/libwebsockets/fonts/
%{_libdir}/%{name}.so.*

%files devel
%{_includedir}/*.h
%{_includedir}/%{name}
%{_libdir}/*.so
%{_libdir}/cmake/libwebsockets/
%{_libdir}/pkgconfig/libwebsockets.pc
%{_libdir}/pkgconfig/libwebsockets_static.pc

%changelog
%autochangelog
