# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           libeconf
Version:        0.8.8
Release:        %autorelease
Summary:        Enhanced config file parser library
License:        MIT
URL:            https://github.com/openSUSE/libeconf
#!RemoteAsset:  sha256:5a11e1153a9b1d8c0b514d9c341b7509c35ebc2a5b2dcfdff82b925a46b6bbd9
Source:         https://github.com/openSUSE/libeconf/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    meson

BuildRequires:  meson
BuildRequires:  pkgconfig

%description
Enhanced config file parser, which merges config files placed
in several locations into one. This package contains the runtime library.

%package        devel
Summary:        Development files for libeconf
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains all necessary include files and libraries needed
to develop applications that use libeconf.

%package        utils
Summary:        Command line interface for libeconf
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    utils
This package contains tools for handling configuration files.

%files
%license LICENSE
%{_libdir}/libeconf.so.0
%{_libdir}/libeconf.so.0.*

%files devel
%{_includedir}/*.h
%{_libdir}/libeconf.so
%{_libdir}/pkgconfig/libeconf.pc
%{_mandir}/man3/*.3*

%files utils
%{_bindir}/econftool
%{_mandir}/man8/econftool.8*

%changelog
%autochangelog
