# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define qt6_version 6.10.0

%define rname kdoctools
# Full KF6 version (e.g. 6.33.0)
%{!?_kf6_version: %global _kf6_version %{version}}

Name:           kf6-kdoctools
Version:        6.33.0
Release:        %autorelease
Summary:        Tools to create documentation from DocBook
License:        LGPL-2.1-or-later AND MIT
URL:            https://www.kde.org
VCS:            git:https://invent.kde.org/frameworks/kdoctools
#!RemoteAsset:  sha256:ef36b2a0ab0f158f8311d45f89dccc0b68db69295857044711cc6c3c9ebf2d73
Source:         https://download.kde.org/stable/frameworks/6.33/%{rname}-%{version}.tar.xz
BuildSystem:    cmake

# Configure language entities before generating translated man pages.
# Upstream-Status: Submitted [https://invent.kde.org/frameworks/kdoctools/-/merge_requests/119]
# https://invent.kde.org/frameworks/kdoctools/-/commit/09073e74e644f3d09b90513b8a461002c93feb2d
Patch0:         2000-configure-language-entities-before-translated-manpages.patch

BuildRequires:  docbook-xsl
BuildRequires:  docbook-dtds
BuildRequires:  kf6-extra-cmake-modules >= %{_kf6_version}
BuildRequires:  perl-URI
BuildRequires:  perl-Exporter
BuildRequires:  perl-MIME-Base64
BuildRequires:  pkgconfig
BuildRequires:  cmake(KF6Archive) >= %{_kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{_kf6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6ToolsTools) >= %{qt6_version}
BuildRequires:  qt6-qttools
BuildRequires:  qt6-doctools
BuildRequires:  qt6-linguist
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libxslt)

%description
Provides tools to generate documentation in various format from DocBook files.

%package        devel
Summary:        Build environment for kdoctools
Requires:       docbook-xsl
Requires:       kf6-extra-cmake-modules >= %{_kf6_version}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       libxslt-devel
Requires:       cmake(Qt6Core) >= %{qt6_version}

%description    devel
Provides tools to generate documentation in various format from DocBook files.
Development files.

%install -a
# Use langpacks macro to auto-split translations
%find_lang %{name} --with-qt --all-name --generate-subpackages

%check -p
export QT_QPA_PLATFORM=offscreen
export QT_LOGGING_TO_CONSOLE=1

%files -f %{name}.lang
%license LICENSES/*.txt
%doc README.md
%{_kf6_libdir}/libKF6DocTools.so.*
%{_kf6_bindir}/checkXML6
%{_kf6_bindir}/meinproc6
# The HTML files need to be in the main package or khelpcenter will have display issues
%{_kf6_htmldir}/*/
%{_kf6_datadir}/kdoctools/
%{_kf6_mandir}/man1/*.1*
%{_kf6_mandir}/man7/*.7*
%{_datadir}/man/*/man1/*.1*
%{_datadir}/man/*/man7/*.7*

%files devel
%{_kf6_cmakedir}/KF6DocTools/
%{_kf6_includedir}/KDocTools/
%{_libdir}/libKF6DocTools.so

%changelog
%autochangelog
