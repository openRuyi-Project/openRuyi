# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: sunyuechi <sunyuechi@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# librdkafka uses mklove configure, which rejects --disable-rpath and --docdir.
%define buildsystem_autotools_conf() %configure %*

Name:           librdkafka
Version:        2.16.0
Release:        %autorelease
Summary:        Apache Kafka C/C++ client library
License:        BSD-2-Clause AND BSD-3-Clause AND MIT AND Zlib AND Apache-2.0
URL:            https://github.com/confluentinc/librdkafka
#!RemoteAsset:  sha256:e6b61de61d3282879a88e4ee3d9f634a8b05bf78a9198dfc25c4820c0c9ed231
Source:         %{url}/archive/refs/tags/v%{version}.tar.gz#/librdkafka-%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --no-download
BuildOption(conf):  --enable-zlib
BuildOption(conf):  --enable-zstd
BuildOption(conf):  --enable-ssl
BuildOption(conf):  --enable-gssapi
BuildOption(conf):  --enable-curl
BuildOption(conf):  --enable-lz4-ext

BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(libsasl2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(zlib)

%description
librdkafka is a C library implementation of the Apache Kafka protocol,
providing Producer, Consumer and Admin clients. It was designed with message
delivery reliability and high performance in mind.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files, shared library symlinks, and pkg-config
files needed to develop applications that link against %{name}.

%install -a
rm -f %{buildroot}%{_libdir}/lib*.a
rm -f %{buildroot}%{_libdir}/pkgconfig/*-static.pc
rm -rf %{buildroot}%{_docdir}/%{name}

%files
%doc CHANGELOG.md CONFIGURATION.md INTRODUCTION.md README.md
%license LICENSE LICENSES.txt
%license LICENSE.cjson LICENSE.crc32c LICENSE.fnv1a LICENSE.hdrhistogram
%license LICENSE.lz4 LICENSE.murmur2 LICENSE.nanopb LICENSE.opentelemetry
%license LICENSE.pycrc LICENSE.queue LICENSE.regexp LICENSE.snappy
%license LICENSE.tinycthread LICENSE.wingetopt
%{_libdir}/librdkafka.so.*
%{_libdir}/librdkafka++.so.*

%files devel
%{_includedir}/librdkafka/
%{_libdir}/librdkafka.so
%{_libdir}/librdkafka++.so
%{_libdir}/pkgconfig/rdkafka.pc
%{_libdir}/pkgconfig/rdkafka++.pc

%changelog
%autochangelog
