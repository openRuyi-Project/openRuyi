# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.30.0
%define qt6_version 6.11.0

Name:           krdp
Version:        6.8.2
Release:        %autorelease
Summary:        Remote Desktop Protocol server for KDE Plasma
License:        GPL-2.0-or-later AND (LGPL-2.1-only OR LGPL-3.0-only) AND BSD-2-Clause
URL:            https://invent.kde.org/plasma/krdp
VCS:            git:https://invent.kde.org/plasma/krdp.git
#!RemoteAsset:  sha256:d4e651aca79f83d6da71de1b36e87d38b123fa8fcf066c2294a55a43b3675de4
Source0:        https://download.kde.org/stable/plasma/%{version}/%{name}-%{version}.tar.xz
BuildSystem:    cmake

# Use the progressive codec when KPipeWire has no H.264 encoder.
Patch0:         2000-fall-back-to-progressive-without-h264.patch

BuildOption(conf):  -DBUILD_EXAMPLES=OFF
BuildOption(conf):  -DBUILD_TESTING=ON
BuildOption(conf):  -DKDE_INSTALL_SYSTEMDUSERUNITDIR=%{_userunitdir}

BuildRequires:  dbus-tools
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  kf6-rpm-macros
BuildRequires:  kirigami-addons
BuildRequires:  openssl
BuildRequires:  pkgconfig
BuildRequires:  qt6-qtbase-private-devel >= %{qt6_version}
BuildRequires:  systemd-rpm-macros
BuildRequires:  cmake(FreeRDP) >= 3.1
BuildRequires:  cmake(FreeRDP-Server) >= 3.1
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6KCMUtils) >= %{kf6_version}
BuildRequires:  cmake(KF6StatusNotifierItem) >= %{kf6_version}
BuildRequires:  cmake(KPipeWire) >= %{version}
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Keychain)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(WinPR) >= 3.1
BuildRequires:  pkgconfig(libei-1.0) >= 1.6
BuildRequires:  pkgconfig(libsystemd) >= 254
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(xkbcommon)

Requires:       kf6-kirigami >= %{kf6_version}
Requires:       kirigami-addons
# ei_device_text_keysym was added without a SONAME change.
Requires:       libei%{?_isa} >= 1.6
Requires:       openssl
Requires:       qt6-qtdeclarative >= %{qt6_version}
Recommends:     xdg-desktop-portal-kde

%description
KRdp shares a Plasma Wayland session with Remote Desktop Protocol (RDP)
clients. It includes a server and a System Settings module for configuring
remote access, user credentials and TLS certificates.

%package        devel
Summary:        CMake configuration and linker files for KRdp
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kf6-extra-cmake-modules
Requires:       cmake(Qt6Core)

%description    devel
This package contains the CMake configuration and linker symlink for KRdp.

%install -a
%find_lang %{name} --with-qt --all-name --generate-subpackages

%check
# Run the System Settings smoke test without a display or GPU.
export QT_QPA_PLATFORM=offscreen
export QT_QUICK_BACKEND=software
export XDG_DATA_HOME="$PWD/test-data"
dbus-run-session -- sh -c '%{ctest}'

%post
%systemd_user_post app-org.kde.krdpserver.service

%preun
%systemd_user_preun app-org.kde.krdpserver.service

%postun
%systemd_user_postun app-org.kde.krdpserver.service

%files -f %{name}.lang
%doc README.md
%license LICENSES/*
%{_kf6_applicationsdir}/kcm_krdpserver.desktop
%{_kf6_applicationsdir}/org.kde.krdpserver.desktop
%{_kf6_bindir}/krdpserver
%{_kf6_configkcfgdir}/krdpserversettings.kcfg
%{_kf6_debugdir}/kcm_krdpserver.categories
%{_kf6_debugdir}/krdp.categories
%{_kf6_libdir}/libKRdp.so.*
%{_kf6_plugindir}/plasma/kcms/systemsettings/kcm_krdpserver.so
%{_userpresetdir}/00-krdp.preset
%{_userunitdir}/app-org.kde.krdpserver.service

%files devel
%{_kf6_cmakedir}/KRdp/
%{_kf6_libdir}/libKRdp.so

%changelog
%autochangelog
