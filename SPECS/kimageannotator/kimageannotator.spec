# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           kImageAnnotator
%define qt6_version     6.9.0

Name:           kimageannotator
Version:        0.7.2
Release:        %autorelease
Summary:        Library and a tool for annotating images
License:        LGPL-3.0-or-later
URL:            https://github.com/ksnip/kImageAnnotator
VCS:            git:https://github.com/ksnip/kImageAnnotator.git
#!RemoteAsset:  sha256:7eb593d975b1590a184354ef68dbc3c26479d58eaea00de461d73695176f623c
Source0:        https://github.com/ksnip/kImageAnnotator/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(prep):  -n %{_name}-%{version}
BuildOption(conf):  -DBUILD_WITH_QT6=ON
BuildOption(conf):  -DBUILD_TESTS=OFF
BuildOption(conf):  -DBUILD_EXAMPLE=OFF

BuildRequires:  qt6-linguist
BuildRequires:  cmake(kColorPicker-Qt6) >= 0.3.1
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  cmake(Qt6LinguistTools) >= %{qt6_version}
BuildRequires:  cmake(Qt6Svg) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  pkgconfig(x11)

%description
Library and a tool for annotating images. Part of the ksnip project.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(Qt6Svg) >= %{qt6_version}
Requires:       cmake(Qt6Widgets) >= %{qt6_version}

%description    devel
This package contains the header files and CMake configuration needed to
build applications using the Qt6 variant of kImageAnnotator.

%install -a
%find_lang %{_name} --with-qt

%files -f %{_name}.lang
%doc CHANGELOG.md README.md
%license LICENSE
%{_libdir}/libkImageAnnotator.so.0*
%dir %{_datadir}/kImageAnnotator
%dir %{_datadir}/kImageAnnotator/translations

%files devel
%{_includedir}/kImageAnnotator-Qt6/
%{_libdir}/cmake/kImageAnnotator-Qt6/
%{_libdir}/libkImageAnnotator.so

%changelog
%autochangelog
