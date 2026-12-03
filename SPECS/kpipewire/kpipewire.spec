# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 0

%define kf6_version 6.18.0
%define qt6_version 6.9.0

%define _sover 6

# Full Plasma 6 version (e.g. 6.0.0)
%{!?_plasma6_bugfix: %global _plasma6_bugfix %{version}}
# Latest ABI-stable Plasma (e.g. 6.0 in KF6, but 6.0.80 in KUF)
%{!?_plasma6_version: %define _plasma6_version %(echo %{_plasma6_bugfix} | awk -F. '{print $1"."$2}')}

Name:           kpipewire
Version:        6.8.2
Release:        %autorelease
Summary:        PipeWire integration for KDE Plasma
%if %{with tests}
License:        (LGPL-2.0-only AND LGPL-3.0-only) AND (LGPL-2.0-or-later AND LGPL-2.1-or-later)
%else
License:        LGPL-2.0-only AND LGPL-3.0-only
%endif
URL:            https://www.kde.org
VCS:            git:https://invent.kde.org/plasma/kpipewire.git
#!RemoteAsset:  sha256:2e31626f72cb2154fef14e922cb6021f970bf8d87568ab8163b720dd1a7c17a5
Source:         https://invent.kde.org/plasma/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildSystem:    cmake

%if %{with tests}
BuildOption(conf):  -DBUILD_TESTING=ON
BuildOption(conf):  -DINSTALL_TESTS=ON
%else
BuildOption(conf):  -DBUILD_TESTING=OFF
BuildOption(conf):  -DINSTALL_TESTS=OFF
%endif

BuildRequires:  kf6-extra-cmake-modules
BuildRequires:  pkgconfig
BuildRequires:  qt6-qtbase-private-devel >= %{qt6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  cmake(Qt6DBus) >= %{qt6_version}
BuildRequires:  cmake(Qt6OpenGL) >= %{qt6_version}
BuildRequires:  cmake(Qt6QmlIntegration) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick) >= %{qt6_version}
BuildRequires:  cmake(Qt6QuickTest) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6WaylandClient) >= %{qt6_version}
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
%if %{with tests}
BuildRequires:  pkgconfig(wayland-client)
# Programs used by the upstream build-time integration tests.
BuildRequires:  dbus-tools
BuildRequires:  pipewire
BuildRequires:  procps
BuildRequires:  pulseaudio
BuildRequires:  qt6-qtbase-gui
BuildRequires:  wireplumber
%endif

%if %{with tests}
Requires:       kf6-kirigami
Requires:       plasma-workspace
%endif

%description
KPipeWire provides PipeWire integration for the Plasma desktop and mobile shells.

%package        devel
Summary:        Development files for kpipewire
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(Qt6QmlIntegration) >= %{qt6_version}
Requires:       pkgconfig(epoxy)
Requires:       pkgconfig(libpipewire-0.3)

%description    devel
KPipeWire provides PipeWire integration for the Plasma desktop and mobile shells.
This package provides the development files needed to build applications
which use KPipeWire.

%check
export QT_QPA_PLATFORM=offscreen
export QT_QUICK_BACKEND=software
export KDECI_BUILD=1
export XDG_RUNTIME_DIR="$(mktemp -d)"
trap 'rm -rf "$XDG_RUNTIME_DIR"' EXIT
check_wrapper=()
%if %{with tests}
check_wrapper=(dbus-run-session --)
%endif
# The ctest macro expands to multiple lines, so run it in a shell function.
run_ctest() {
%ctest
}
export -f run_ctest
"${check_wrapper[@]}" bash -c run_ctest

%install -a
# Use langpacks macro to auto-split translations
%find_lang %{name} --with-qt --all-name --generate-subpackages

%files -f %{name}.lang
%doc README.md
%license LICENSES/*
%{_kf6_libdir}/libKPipeWire.so.*
%{_kf6_debugdir}/kpipewire.categories
%{_kf6_libdir}/libKPipeWireRecord.so.*
%{_kf6_debugdir}/kpipewirerecord.categories
%{_kf6_libdir}/libKPipeWireDmaBuf.so.*
%{_kf6_libdir}/libKPipeWireMonitor.so.*
%{_kf6_qmldir}/org/kde/pipewire/
%if %{with tests}
%{_bindir}/recordme
%{_bindir}/kpipewireheadlesstest
%{_bindir}/xdp-recordme
%{_datadir}/applications/org.kde.recordme.desktop
%{_datadir}/applications/org.kde.kpipewireheadlesstest.desktop
%endif

%files devel
%{_includedir}/KPipeWire/
%{_kf6_cmakedir}/KPipeWire/
%{_kf6_libdir}/libKPipeWire.so
%{_kf6_libdir}/libKPipeWireRecord.so
%{_kf6_libdir}/libKPipeWireDmaBuf.so
%{_kf6_libdir}/libKPipeWireMonitor.so

%changelog
%autochangelog
