# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.18.0
%define qt6_version 6.9.0

# Full Plasma 6 version (e.g. 6.0.0)
%{!?_plasma6_bugfix: %define _plasma6_bugfix %{version}}

Name:           breeze-gtk
Version:        6.8.2
Release:        %autorelease
Summary:        Breeze widget theme for GTK
License:        BSD-3-Clause
URL:            https://www.kde.org
VCS:            git:https://invent.kde.org/plasma/breeze-gtk.git
#!RemoteAsset:  sha256:2e2c9517c5c2c22c80d888ccb36cf0f0f412a34494e0fb5fa7602de443007ba8
Source0:        https://invent.kde.org/plasma/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF

BuildRequires:  cmake >= 3.16
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  sassc
BuildRequires:  breeze-style >= %{_plasma6_bugfix}
BuildRequires:  cmake(Breeze) >= %{_plasma6_bugfix}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  pkgconfig(py3cairo)
BuildRequires:  pkgconfig(python3)

Supplements:    (breeze and gtk3)

%description
Breeze-GTK is a GTK theme that matches the look of the Breeze style of
KDE Plasma, so GTK applications blend in with the rest of the desktop.

%files
%doc README.md
%license LICENSES/*
%{_datadir}/themes/Breeze/
%{_datadir}/themes/Breeze-Dark/

%changelog
%autochangelog
