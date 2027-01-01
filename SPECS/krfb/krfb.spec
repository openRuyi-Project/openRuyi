# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.2.0
%define qt6_version 6.5.0

Name:           krfb
Version:        26.08.1
Release:        %autorelease
Summary:        Desktop sharing over VNC for KDE
License:        GPL-2.0-or-later AND GPL-3.0-or-later AND (LGPL-2.1-only OR LGPL-3.0-only) AND GFDL-1.2-or-later
URL:            https://apps.kde.org/krfb/
VCS:            git:https://invent.kde.org/network/krfb.git
#!RemoteAsset:  sha256:4f84ade2d03a0452fa9f9553b95101c24b86b7eebc2e81d3f1d5fea904dd41dd
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildRequires:  docbook-dtds
BuildRequires:  docbook-xsl
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  kf6-rpm-macros
BuildRequires:  pkgconfig
BuildRequires:  qt6-qtbase-private-devel >= %{qt6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DNSSD) >= %{kf6_version}
BuildRequires:  cmake(KF6DocTools) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6StatusNotifierItem) >= %{kf6_version}
BuildRequires:  cmake(KF6Wallet) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6WindowSystem) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KPipeWire)
BuildRequires:  cmake(KWayland)
BuildRequires:  cmake(LibVNCServer) >= 0.9.14
BuildRequires:  cmake(PlasmaWaylandProtocols) >= 1.5.0
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-damage)
BuildRequires:  pkgconfig(xcb-image)
BuildRequires:  pkgconfig(xcb-render)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xtst)
# LibVNCServer exports absolute paths to these libraries in its CMake targets.
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(libgcrypt)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(lzo2)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(zlib)

Recommends:     xdg-desktop-portal-kde

%description
Krfb lets a VNC client view or control an existing desktop session.
It supports X11 and PipeWire screen capture and includes a utility for
sharing a virtual monitor.

%install -a
chmod 0644 %{buildroot}%{_kf6_applicationsdir}/org.kde.krfb*.desktop
%find_lang %{name} --with-qt --with-html --all-name --generate-subpackages

%files -f %{name}.lang
%doc AUTHORS README
%license COPYING* LICENSES/*
%{_kf6_applicationsdir}/org.kde.krfb.desktop
%{_kf6_applicationsdir}/org.kde.krfb.virtualmonitor.desktop
%{_kf6_appstreamdir}/org.kde.krfb.appdata.xml
%{_kf6_bindir}/krfb
%{_kf6_bindir}/krfb-virtualmonitor
%{_kf6_debugdir}/krfb.categories
%{_kf6_iconsdir}/hicolor/48x48/apps/krfb.png
%{_kf6_iconsdir}/hicolor/scalable/apps/krfb.svgz
%{_kf6_libdir}/libkrfbprivate.so.*
%{_kf6_plugindir}/krfb/
%{_kf6_sharedir}/krfb/

%changelog
%autochangelog
