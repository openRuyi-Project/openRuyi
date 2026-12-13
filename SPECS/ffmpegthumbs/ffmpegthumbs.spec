# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.19.0
%define qt6_version 6.9.0

Name:           ffmpegthumbs
Version:        26.08.1
Release:        %autorelease
Summary:        Video thumbnail generator for KDE file managers
License:        GPL-2.0-or-later
URL:            https://apps.kde.org/ffmpegthumbs
VCS:            git:https://invent.kde.org/multimedia/ffmpegthumbs.git
#!RemoteAsset:  sha256:b02113fe6cf3196ee4d5cfe59fc4da52a61dc21b727d085d233ca8fc7a94bcc0
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswscale)

Provides:       kffmpegthumbnailer = %{version}-%{release}

%description
FFmpegThumbs is a video thumbnail generator for KDE file managers like
Dolphin and Konqueror. It enables them to show preview images for video
files using FFmpeg.

%files
%license LICENSES/*
%{_kf6_appstreamdir}/org.kde.ffmpegthumbs.metainfo.xml
%{_kf6_configkcfgdir}/ffmpegthumbnailersettings5.kcfg
%{_kf6_debugdir}/ffmpegthumbs.categories
%dir %{_kf6_plugindir}/kf6/thumbcreator
%{_kf6_plugindir}/kf6/thumbcreator/ffmpegthumbs.so

%changelog
%autochangelog
