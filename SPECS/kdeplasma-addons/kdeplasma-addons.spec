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

Name:           kdeplasma-addons
Version:        6.8.2
Release:        %autorelease
Summary:        Additional widgets, runners and wallpapers for KDE Plasma
License:        GPL-2.0-or-later
URL:            https://www.kde.org
VCS:            git:https://invent.kde.org/plasma/kdeplasma-addons.git
#!RemoteAsset:  sha256:56db0c80ae0c53e03fa5bd879207bc0d7a23261aadf3c3ca00f378d0c673e0e5
Source0:        https://invent.kde.org/plasma/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
# The QMK helper needs Rust crates that are not packaged
Patch2000:      2000-make-qmk-helper-optional.patch
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF

BuildRequires:  cmake >= 3.16
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6Auth) >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Declarative) >= %{kf6_version}
BuildRequires:  cmake(KF6GlobalAccel) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Holidays) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6ItemModels) >= %{kf6_version}
BuildRequires:  cmake(KF6JobWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6KCMUtils) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6KirigamiPlatform) >= %{kf6_version}
BuildRequires:  cmake(KF6KirigamiAddons)
BuildRequires:  cmake(KF6NewStuff) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6Purpose) >= %{kf6_version}
BuildRequires:  cmake(KF6Runner) >= %{kf6_version}
BuildRequires:  cmake(KF6Service) >= %{kf6_version}
BuildRequires:  cmake(KF6Sonnet) >= %{kf6_version}
BuildRequires:  cmake(KF6Svg) >= %{kf6_version}
BuildRequires:  cmake(KF6UnitConversion) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(Plasma) >= %{_plasma6_version}
BuildRequires:  cmake(Plasma5Support) >= %{_plasma6_version}
BuildRequires:  cmake(PlasmaQuick) >= %{_plasma6_version}
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6DBus) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  cmake(Qt6Network) >= %{qt6_version}
BuildRequires:  cmake(Qt6Qml) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick3D) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6WebEngineQuick) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)

Requires:       kf6-kitemmodels >= %{kf6_version}
Requires:       kirigami-addons
Requires:       qt6-qtquick3d >= %{qt6_version}
Recommends:     kf6-purpose >= %{kf6_version}

Provides:       plasma-addons = %{version}-%{release}

%description
This package contains additional widgets, KRunner plugins, wallpapers and
KWin effects for KDE Plasma, such as the color picker, notes, dictionary,
weather report, unit converter, picture of the day and the desktop cube.

%package     -n kate-krunner-plugin
Summary:        KRunner plugin for searching Kate sessions
Requires:       kate
Supplements:    kate

%description -n kate-krunner-plugin
This package contains a KRunner plugin to search and open Kate sessions.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(KF6CoreAddons) >= %{kf6_version}
Requires:       cmake(Qt6Gui) >= %{qt6_version}

%description    devel
This package contains the libraries and header files for developing
picture of the day providers and weather data sources for %{name}.

%install -a
# Use langpacks macro to auto-split translations
%find_lang %{name} --with-qt --all-name --generate-subpackages

%files -f %{name}.lang
%doc README.md
%license LICENSES/*
%{_kf6_dbuspolicydir}/org.kde.kameleonhelper.conf
%{_kf6_debugdir}/kdeplasma-addons.categories
%{_kf6_debugdir}/kdeplasma-addons.renamecategories
%{_kf6_iconsdir}/hicolor/scalable/apps/accessories-dictionary.svgz
%{_kf6_knsrcfilesdir}/comic.knsrc
%{_kf6_libdir}/libplasmapotdprovidercore.so.*
%{_kf6_libdir}/libplasmaweatherdata.so.*
%{_kf6_libdir}/libplasmaweatherion.so.*
%{_kf6_libexecdir}/kauth/kameleonhelper
%{_kf6_notificationsdir}/plasma_applet_timer.notifyrc
%{_kf6_plugindir}/kf6/kded/kameleon.so
%{_kf6_plugindir}/kf6/krunner/kcms/kcm_krunner_charrunner.so
%{_kf6_plugindir}/kf6/krunner/kcms/kcm_krunner_dictionary.so
%{_kf6_plugindir}/kf6/krunner/kcms/kcm_krunner_spellcheck.so
%{_kf6_plugindir}/kf6/krunner/krunner_charrunner.so
%{_kf6_plugindir}/kf6/krunner/krunner_colors.so
%{_kf6_plugindir}/kf6/krunner/krunner_dictionary.so
%{_kf6_plugindir}/kf6/krunner/krunner_konsoleprofiles.so
%{_kf6_plugindir}/kf6/krunner/krunner_spellcheck.so
%{_kf6_plugindir}/kf6/krunner/org.kde.datetime.so
%{_kf6_plugindir}/kf6/krunner/unitconverter.so
%{_kf6_plugindir}/kf6/packagestructure/plasma_comic.so
%{_kf6_plugindir}/kwin/effects/configs/kwin_cube_config.so
%{_kf6_plugindir}/plasma/applets/*.so
%{_kf6_plugindir}/plasma/weather_ions/
%{_kf6_plugindir}/plasmacalendarplugins/alternatecalendar.so
%{_kf6_plugindir}/plasmacalendarplugins/alternatecalendar/
%{_kf6_plugindir}/plasmacalendarplugins/astronomicalevents.so
%{_kf6_plugindir}/plasmacalendarplugins/astronomicalevents/
%{_kf6_plugindir}/potd/
%{_kf6_qmldir}/org/kde/plasma/private/*
%{_kf6_qmldir}/org/kde/plasma/wallpapers/*
%{_kf6_qmldir}/org/kde/plasmacalendar/astronomicaleventsconfig/
%{_kf6_sharedir}/dbus-1/system-services/org.kde.kameleonhelper.service
%{_kf6_sharedir}/kwin/effects/cube/
%{_kf6_sharedir}/kwin/scripts/virtualdesktopsonlyonprimary/
%{_kf6_sharedir}/kwin/tabbox/*
%{_kf6_sharedir}/plasma/desktoptheme/default/weather/
%{_kf6_sharedir}/plasma/desktoptheme/default/widgets/*
%{_kf6_sharedir}/plasma/plasmoids/*
%{_kf6_sharedir}/plasma/wallpapers/*
%dir %{_kf6_sharedir}/plasma/weather
%{_kf6_sharedir}/plasma/weather/noaa_station_list.xml
%{_kf6_sharedir}/polkit-1/actions/org.kde.kameleonhelper.policy

%files -n kate-krunner-plugin
%{_kf6_plugindir}/kf6/krunner/krunner_katesessions.so

%files devel
%{_includedir}/plasma/potdprovider/
%{_includedir}/plasma/weather/
%{_kf6_cmakedir}/PlasmaPotdProvider/
%{_kf6_cmakedir}/PlasmaWeather/
%{_kf6_libdir}/libplasmapotdprovidercore.so
%{_kf6_libdir}/libplasmaweatherdata.so
%{_kf6_libdir}/libplasmaweatherion.so
%{_kf6_sharedir}/kdevappwizard/templates/plasmapotdprovider.tar.bz2

%changelog
%autochangelog
