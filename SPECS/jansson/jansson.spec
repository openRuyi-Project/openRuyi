# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jansson
Version:        2.15.1
Release:        %autorelease
Summary:        A C library for encoding, decoding and manipulating JSON data
License:        MIT
URL:            https://www.digip.org/jansson/
VCS:            git:https://github.com/akheron/jansson
#!RemoteAsset:  sha256:f9aa4b3ec8496fee69db94f06f3d76fd4a26b012ee9bf1e917078c2cd2841881
Source0:        https://github.com/akheron/jansson/releases/download/v%{version}/%{name}-%{version}.tar.bz2
BuildSystem:    autotools

BuildOption(conf):  --disable-static

BuildRequires:  bzip2

%description
Jansson is a C library for encoding, decoding and manipulating JSON data.

%package        devel
Summary:        files for jansson development
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
files for jansson development

%files
%license LICENSE
%{_libdir}/libjansson.so.*

%files devel
%license LICENSE
%doc CHANGES
%{_libdir}/libjansson.so
%{_libdir}/pkgconfig/jansson.pc
%{_includedir}/jansson*.h

%changelog
%autochangelog
