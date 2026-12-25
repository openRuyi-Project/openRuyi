# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.18.0

Name:           ocean-sound-theme
Version:        6.8.2
Release:        %autorelease
Summary:        Ocean Sound Theme for Plasma
License:        CC-BY-SA-4.0
URL:            https://www.kde.org
VCS:            git:https://invent.kde.org/plasma/ocean-sound-theme.git
#!RemoteAsset:  sha256:81a9e992ae3de7e24b40fc759ca46b9c03b644cb0e5b033b84199a4f11962414
Source0:        https://invent.kde.org/plasma/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    cmake

BuildRequires:  cmake >= 3.16
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(Qt6Core)

%description
Ocean is the default sound theme of KDE Plasma. It provides the event and
notification sounds used by the desktop.

%files
%doc README.md
%license LICENSES/*
%{_datadir}/sounds/ocean/

%changelog
%autochangelog
