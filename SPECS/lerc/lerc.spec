# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: zhangjinqiang <jinqiang.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lerc
Version:        4.3.1
Release:        %autorelease
Summary:        Limited Error Raster Compression library
License:        Apache-2.0
URL:            https://github.com/Esri/lerc
#!RemoteAsset:  sha256:38daedd29f8ad4648fe7176a5a0a846b6b9472d26ada08c626dde899cece0806
Source0:        %{url}/archive/refs/tags/v%{version}/%{version}.tar.gz
BuildSystem:    cmake

BuildRequires:  cmake

%description
LERC is an image and raster compression library that supports controlled
lossy and lossless compression for all common pixel types.

%package        devel
Summary:        Development files for LERC
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and pkg-config metadata for developing applications with LERC.

%files
%license LICENSE
%{_libdir}/libLerc.so.*

%files devel
%{_includedir}/Lerc_c_api.h
%{_includedir}/Lerc_types.h
%{_libdir}/libLerc.so
%{_libdir}/pkgconfig/Lerc.pc

%changelog
%autochangelog
