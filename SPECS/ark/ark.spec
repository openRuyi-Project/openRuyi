# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.19.0
%define qt6_version 6.9.0

Name:           ark
Version:        26.08.1
Release:        %autorelease
Summary:        Archive manager
License:        GPL-2.0-or-later
URL:            https://apps.kde.org/ark/
VCS:            git:https://invent.kde.org/utilities/ark.git
#!RemoteAsset:  sha256:0b277a28263074359ce1a1b994c83e974187c0901e320dcbac6042e104b4d8ce
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DocTools) >= %{kf6_version}
BuildRequires:  cmake(KF6FileMetaData) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Parts) >= %{kf6_version}
BuildRequires:  cmake(KF6Pty) >= %{kf6_version}
BuildRequires:  cmake(KF6Service) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6WindowSystem) >= %{kf6_version}
BuildRequires:  cmake(Qt6Concurrent) >= %{qt6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libarchive) >= 3.3.3
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libzip) >= 1.3.0
BuildRequires:  pkgconfig(zlib)
BuildRequires:  docbook-xsl
BuildRequires:  docbook-dtds

Requires:       bzip2
Requires:       gzip
Requires:       unzip
Recommends:     p7zip
Recommends:     unrar
Suggests:       lzop

%description
Ark is a program for managing various archive formats.

Archives can be viewed, extracted, created and modified from within Ark.
The program can handle various formats such as tar, gzip, bzip2, zip,
rar and 7z (if appropriate command-line programs are installed).

%install -a
# Use langpacks macro to auto-split translations
%find_lang %{name} --with-qt --all-name --with-man --with-html --generate-subpackages

%files -f %{name}.lang
%doc README.md
%doc %{_kf6_mandir}/man1/ark.1*
%license LICENSES/*
%config(noreplace) %{_kf6_sysconfdir}/xdg/arkrc
%{_kf6_applicationsdir}/org.kde.ark.desktop
%{_kf6_appstreamdir}/org.kde.ark.appdata.xml
%{_kf6_bindir}/ark
%{_kf6_configkcfgdir}/ark.kcfg
%{_kf6_debugdir}/ark.categories
%{_kf6_iconsdir}/hicolor/*/apps/ark.*
%{_kf6_sharedir}/kconf_update/ark_move_dirhistory_to_state_config*
%{_kf6_libdir}/libkerfuffle.so.*
%dir %{_kf6_plugindir}/kerfuffle
%{_kf6_plugindir}/kerfuffle/kerfuffle_*.so
%{_kf6_plugindir}/kf6/kfileitemaction/compressfileitemaction.so
%{_kf6_plugindir}/kf6/kfileitemaction/extractfileitemaction.so
%{_kf6_plugindir}/kf6/kio_dnd/extracthere.so
%dir %{_kf6_plugindir}/kf6/parts
%{_kf6_plugindir}/kf6/parts/arkpart.so

%changelog
%autochangelog
