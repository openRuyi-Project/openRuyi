# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.19.0
%define qt6_version 6.9.0

Name:           libkdcraw
Version:        26.08.1
Release:        %autorelease
Summary:        A C++ interface around LibRaw library
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/graphics/libkdcraw
VCS:            git:https://invent.kde.org/graphics/libkdcraw.git
#!RemoteAsset:  sha256:cf49479043a75557f82b0213019c45291d612267e454b66d939f04b189c4f182
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF
BuildOption(conf):  -DQT_MAJOR_VERSION=6

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  pkgconfig(libraw) >= 0.15

%description
Libkdcraw is a C++ interface around LibRaw library used to decode RAW
picture files. More information about LibRaw can be found at
https://www.libraw.org.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(Qt6Gui) >= %{qt6_version}

%description    devel
This package contains the header files and CMake configuration needed to
build applications using libkdcraw (Qt6).

%files
%doc AUTHORS README
%license LICENSES/*
%{_kf6_debugdir}/libkdcraw.categories
%{_kf6_libdir}/libKDcrawQt6.so.*

%files devel
%{_includedir}/KDcrawQt6/
%{_kf6_cmakedir}/KDcrawQt6/
%{_kf6_libdir}/libKDcrawQt6.so

%changelog
%autochangelog
