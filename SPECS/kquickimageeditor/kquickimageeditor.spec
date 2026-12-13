# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.13.0
%define qt6_version 6.8.0

Name:           kquickimageeditor
Version:        0.7.0.1
Release:        %autorelease
Summary:        QtQuick components providing basic image editing capabilities
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/libraries/kquickimageeditor
VCS:            git:https://invent.kde.org/libraries/kquickimageeditor.git
#!RemoteAsset:  sha256:b65f32c44bd126cea5e1b5a6eb7cb0eb517277cb8de06675fa6be624b7da381a
Source0:        https://download.kde.org/stable/%{name}/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=ON

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(Qt6Concurrent) >= %{qt6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6Qml) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick) >= %{qt6_version}
BuildRequires:  cmake(Qt6ShaderTools) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  pkgconfig(libhwy) >= 1.3.0

Requires:       kf6-kirigami >= %{kf6_version}
Requires:       qt6-qtdeclarative >= %{qt6_version}

%description
KQuickImageEditor is a set of QtQuick components providing basic image
editing capabilities, such as cropping, rotating, resizing and annotating
images.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(Qt6Quick) >= %{qt6_version}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%check -p
export QT_QPA_PLATFORM=offscreen

%files
%doc README.md
%license LICENSES/*
%{_kf6_libdir}/libKQuickImageEditor.so.*
%{_kf6_qmldir}/org/kde/kquickimageeditor/

%files devel
%{_includedir}/KQuickImageEditor/
%{_kf6_mkspecsdir}/qt_KQuickImageEditor.pri
%{_kf6_cmakedir}/KQuickImageEditor/
%{_kf6_libdir}/libKQuickImageEditor.so

%changelog
%autochangelog
