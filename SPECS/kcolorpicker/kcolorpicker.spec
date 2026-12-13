# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           kColorPicker
%define qt6_version     6.9.0

Name:           kcolorpicker
Version:        0.3.1
Release:        %autorelease
Summary:        QToolButton control with color popup menu
License:        LGPL-3.0-or-later
URL:            https://github.com/ksnip/kColorPicker
VCS:            git:https://github.com/ksnip/kColorPicker.git
#!RemoteAsset:  sha256:e78c785ec4a8a22a48a91835c97601f5704b5076b154415353b0d2697dc0b4f7
Source0:        https://github.com/ksnip/kColorPicker/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(prep):  -n %{_name}-%{version}
BuildOption(conf):  -DBUILD_WITH_QT6=ON
BuildOption(conf):  -DBUILD_TESTS=OFF
BuildOption(conf):  -DBUILD_EXAMPLE=OFF

BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}

%description
QToolButton with color popup menu which lets you select a color.

The popup features a color dialog button which can be used to add
custom colors to the popup menu.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(Qt6Widgets) >= %{qt6_version}

%description    devel
This package contains the header files and CMake configuration needed to
build applications using the Qt6 variant of kColorPicker.

%files
%doc README.md
%license LICENSE
%{_libdir}/libkColorPicker.so.0*

%files devel
%{_includedir}/kColorPicker-Qt6/
%{_libdir}/cmake/kColorPicker-Qt6/
%{_libdir}/libkColorPicker.so

%changelog
%autochangelog
