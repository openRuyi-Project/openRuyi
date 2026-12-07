# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pangomm
Version:        2.46.5
Release:        %autorelease
Summary:        C++ interface for Pango
License:        LGPL-2.1-or-later AND GPL-2.0-only
URL:            https://gitlab.gnome.org/GNOME/pangomm
#!RemoteAsset:  sha256:38ca0b050b065de4e3da0c182df657437757063bbf0c4b6c9567ddba019b1d68
Source0:        https://download.gnome.org/sources/pangomm/2.46/pangomm-%{version}.tar.xz
BuildSystem:    meson

BuildOption(conf):  -Dbuild-documentation=false

BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(cairomm-1.0) >= 1.2.2
BuildRequires:  pkgconfig(glibmm-2.4) >= 2.48.0
BuildRequires:  pkgconfig(pangocairo) >= 1.45.1

%description
pangomm provides a C++ interface to the Pango library.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%files
%license COPYING
%doc NEWS README.md
%{_libdir}/libpangomm-*.so.*

%files devel
%{_includedir}/pangomm-*/
%{_libdir}/libpangomm-*.so
%{_libdir}/pkgconfig/pangomm-1.4.pc
%{_libdir}/pangomm-*/

%changelog
%autochangelog
