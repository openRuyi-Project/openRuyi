# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dav1d
Version:        1.5.5
Release:        %autorelease
Summary:        A fast and small AV1 decoder
License:        BSD-2-Clause
URL:            https://code.videolan.org/videolan/dav1d
#!RemoteAsset:  sha256:76ad07ab121d68407b64a6f50f540c90ca0b066d178bdc9adbea14acf4ce25a9
Source:         https://github.com/videolan/dav1d/archive/refs/tags/%{version}.tar.gz
BuildSystem:    meson

BuildRequires:  meson >= 0.49.0
%ifarch x86_64
BuildRequires:  nasm >= 2.14
%endif
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libxxhash)

%description
dav1d is a cross-platform, high-performance AV1 decoder focused on speed
and correctness.

%package        devel
Summary:        Development files for dav1d
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files and libraries needed to develop
applications that use the dav1d AV1 decoder library.

%files
%license COPYING
%doc CONTRIBUTING.md doc/PATENTS NEWS README.md THANKS.md
%{_bindir}/dav1d
%{_libdir}/libdav1d.so.7*

%files devel
%{_includedir}/dav1d
%{_libdir}/libdav1d.so
%{_libdir}/pkgconfig/dav1d.pc

%changelog
%autochangelog
