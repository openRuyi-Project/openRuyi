# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.30.0
%define qt6_version 6.11.0

# Full Plasma 6 version (e.g. 6.0.0)
%{!?_plasma6_bugfix: %define _plasma6_bugfix %{version}}
# Latest ABI-stable Plasma (e.g. 6.0 in KF6, but 6.0.80 in KUF)
%{!?_plasma6_version: %define _plasma6_version %(echo %{_plasma6_bugfix} | awk -F. '{print $1"."$2}')}

Name:           spectacle
Version:        6.8.2
Release:        %autorelease
Summary:        Screenshot capture utility
License:        GPL-2.0-or-later
URL:            https://apps.kde.org/spectacle/
VCS:            git:https://invent.kde.org/plasma/spectacle.git
#!RemoteAsset:  sha256:3ac28d926e5938f19955c9d4faa683406d4b3f88cb7becf85127896525461c08
Source:         https://invent.kde.org/plasma/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF
BuildOption(conf):  -DKDE_INSTALL_SYSTEMDUSERUNITDIR=%{_userunitdir}

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  kf6-rpm-macros
BuildRequires:  pkgconfig
BuildRequires:  qt6-qtbase-private-devel >= %{qt6_version}
BuildRequires:  systemd-rpm-macros
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DocTools) >= %{kf6_version}
BuildRequires:  cmake(KF6GlobalAccel) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6KirigamiPlatform) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6Prison) >= %{kf6_version}
BuildRequires:  cmake(KF6Purpose) >= %{kf6_version}
BuildRequires:  cmake(KF6StatusNotifierItem) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6WindowSystem) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KPipeWire) >= %{_plasma6_bugfix}
BuildRequires:  cmake(KQuickImageEditor) >= 0.7
BuildRequires:  cmake(LayerShellQt) >= %{_plasma6_bugfix}
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  cmake(Qt6Concurrent) >= %{qt6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6DBus) >= %{qt6_version}
BuildRequires:  cmake(Qt6Multimedia) >= %{qt6_version}
BuildRequires:  cmake(Qt6PrintSupport) >= %{qt6_version}
BuildRequires:  cmake(Qt6Qml) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick) >= %{qt6_version}
BuildRequires:  cmake(Qt6QuickControls2) >= %{qt6_version}
BuildRequires:  cmake(Qt6QuickTemplates2) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6WaylandClient) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  docbook-xsl
BuildRequires:  docbook-dtds
BuildRequires:  pkgconfig(tesseract)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-cursor)
BuildRequires:  pkgconfig(xcb-image)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xcb-util)
BuildRequires:  pkgconfig(xcb-xfixes)

Requires:       kf6-kirigami >= %{kf6_version}
Requires:       kf6-purpose >= %{kf6_version}
Requires:       qt6-qtdeclarative >= %{qt6_version}
Requires:       qt6-qtmultimedia >= %{qt6_version}
Recommends:     qt6-qtimageformats >= %{qt6_version}

%description
Spectacle is a simple application for capturing desktop screenshots. It
can capture images of the entire desktop, a single monitor, the currently
active window, the window currently under the mouse, or a rectangular
region of the screen. It can also record screen videos and recognize text
in screenshots using the Tesseract OCR engine.

%install -a
# Desktop file is installed executable and the kglobalaccel link is absolute
chmod 0644 %{buildroot}%{_kf6_applicationsdir}/org.kde.spectacle.desktop
ln -sf ../applications/org.kde.spectacle.desktop %{buildroot}%{_kf6_sharedir}/kglobalaccel/org.kde.spectacle.desktop

# Use langpacks macro to auto-split translations
%find_lang %{name} --with-qt --all-name --with-html --with-man --generate-subpackages

%files -f %{name}.lang
%doc README.md
%license LICENSES/*
%{_kf6_applicationsdir}/org.kde.spectacle.desktop
%{_kf6_appstreamdir}/org.kde.spectacle.appdata.xml
%{_kf6_bindir}/spectacle
%{_kf6_configkcfgdir}/spectacle.kcfg
%{_kf6_dbusinterfacesdir}/org.kde.Spectacle.xml
%{_kf6_debugdir}/spectacle.categories
%{_kf6_iconsdir}/hicolor/scalable/apps/spectacle.svg
%{_kf6_notificationsdir}/spectacle.notifyrc
%dir %{_kf6_libdir}/kconf_update_bin
%{_kf6_libdir}/kconf_update_bin/spectacle-24.02.0-*
%{_kf6_sharedir}/dbus-1/services/org.kde.Spectacle.service
%{_kf6_sharedir}/dbus-1/services/org.kde.spectacle.service
%{_kf6_sharedir}/kconf_update/spectacle.upd
%dir %{_kf6_sharedir}/kglobalaccel
%{_kf6_sharedir}/kglobalaccel/org.kde.spectacle.desktop
%{_mandir}/man1/spectacle.1*
%{_userunitdir}/app-org.kde.spectacle.service

%changelog
%autochangelog
