# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.19.0
%define qt6_version 6.9.0

Name:           kdegraphics-thumbnailers
Version:        26.08.1
Release:        %autorelease
Summary:        Thumbnailers for various graphic types
# Most sources are GPL-2.0-or-later, ps/gscreator.* is LGPL-2.0-or-later,
# blend/blendercreator.* is LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL,
# metainfo is CC0-1.0
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/graphics/kdegraphics-thumbnailers
VCS:            git:https://invent.kde.org/graphics/kdegraphics-thumbnailers.git
#!RemoteAsset:  sha256:dfa5ff87674eb255fdf25fa7e5adbef387fc712fe9e1180fe6dcced138f3092d
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF
# QMobipocket6 is not packaged
BuildOption(conf):  -DDISABLE_MOBIPOCKET=ON

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KDcrawQt6)
BuildRequires:  cmake(KExiv2Qt6)
BuildRequires:  cmake(KF6Archive) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}

Recommends:     ghostscript

%description
This package contains thumbnailers for KDE to preview PostScript, RAW
camera and Blender files.

%files
%license LICENSES/*
%{_kf6_appstreamdir}/org.kde.kdegraphics-thumbnailers.metainfo.xml
%dir %{_kf6_plugindir}/kf6/thumbcreator
%{_kf6_plugindir}/kf6/thumbcreator/blenderthumbnail.so
%{_kf6_plugindir}/kf6/thumbcreator/gsthumbnail.so
%{_kf6_plugindir}/kf6/thumbcreator/rawthumbnail.so

%changelog
%autochangelog
