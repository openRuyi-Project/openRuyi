# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libimobiledevice-glue
Version:        1.3.3
Release:        %autorelease
Summary:        Library with common code among libimobiledevice projects
License:        LGPL-2.1-or-later AND LicenseRef-openRuyi-Public-Domain
URL:            https://github.com/libimobiledevice/libimobiledevice-glue
#!RemoteAsset:  sha256:fbcc4a17363b9d048699d2445645be7dbe3d33b02c10f13d4f865c7d402ebdb3
Source0:        https://github.com/libimobiledevice/libimobiledevice-glue/archive/refs/tags/%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --disable-static

BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconfig(libplist-2.0)

%description
The libimobiledevice-glue library is library with common code used by libraries
and tools around the libimobiledevice project.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep -a
echo "%{version}" > .tarball-version

%conf -p
autoreconf -fiv

%files
%doc NEWS README.md
%license COPYING
%{_libdir}/libimobiledevice-glue-1.0.so.*

%files devel
%{_includedir}/libimobiledevice-glue/
%{_libdir}/libimobiledevice-glue-1.0.so
%{_libdir}/pkgconfig/libimobiledevice-glue-1.0.pc

%changelog
%autochangelog
