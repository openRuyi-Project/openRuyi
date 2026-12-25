# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.19.0
%define qt6_version 6.9.0

Name:           okular
Version:        26.08.1
Release:        %autorelease
Summary:        A document viewer
License:        GPL-2.0-or-later
URL:            https://okular.kde.org
VCS:            git:https://invent.kde.org/graphics/okular.git
#!RemoteAsset:  sha256:7eb26c37ee42b6657526aeddd1bce71c5556e3865772a677f49b68deb46885d6
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF
BuildOption(conf):  -DOKULAR_UI=both
# discount (Markdown), libspectre (PostScript), ebook-tools (EPub) and
# QMobipocket6 (Mobipocket) are not available in openRuyi
BuildOption(conf):  -DFORCE_NOT_REQUIRED_DEPENDENCIES="Discount;EPub;LibSpectre;QMobiPocket6"

BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  qt6-qtbase-private-devel >= %{qt6_version}
BuildRequires:  cmake(KF6Archive) >= %{kf6_version}
BuildRequires:  cmake(KF6Bookmarks) >= %{kf6_version}
BuildRequires:  cmake(KF6ColorScheme) >= %{kf6_version}
BuildRequires:  cmake(KF6Completion) >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6ConfigWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DocTools) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Kirigami2) >= %{kf6_version}
BuildRequires:  cmake(KF6KirigamiAddons)
BuildRequires:  cmake(KF6Parts) >= %{kf6_version}
BuildRequires:  cmake(KF6Purpose) >= %{kf6_version}
BuildRequires:  cmake(KF6TextWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6ThreadWeaver) >= %{kf6_version}
BuildRequires:  cmake(KF6Wallet) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6WindowSystem) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KExiv2Qt6)
BuildRequires:  cmake(Phonon4Qt6)
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6DBus) >= %{qt6_version}
BuildRequires:  cmake(Qt6PrintSupport) >= %{qt6_version}
BuildRequires:  cmake(Qt6Qml) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick) >= %{qt6_version}
BuildRequires:  cmake(Qt6Svg) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6TextToSpeech) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  cmake(Qt6Xml) >= %{qt6_version}
BuildRequires:  pkgconfig(ddjvuapi) >= 3.5.28
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(poppler-qt6) >= 24.08.0
BuildRequires:  pkgconfig(zlib)
BuildRequires:  docbook-xsl
BuildRequires:  docbook-dtds

Requires:       %{name}-part%{?_isa} = %{version}-%{release}

%description
Okular is a universal document viewer developed by KDE. It supports
PDF, DjVu, TIFF, DVI, XPS, FictionBook, comic books, fax documents,
plain text and many image formats.

%package        part
Summary:        Okular KPart and document generators
Recommends:     cups
Recommends:     ghostscript

%description    part
This package contains the Okular core library, the Okular KPart and the
document format generators used by Okular and other KDE applications.

%package        mobile
Summary:        Document viewer for Plasma Mobile
Requires:       %{name}-part%{?_isa} = %{version}-%{release}
Requires:       kf6-kirigami%{?_isa}
Requires:       kirigami-addons%{?_isa}

%description    mobile
This package contains the touch friendly Kirigami frontend of Okular
for Plasma Mobile.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-part%{?_isa} = %{version}-%{release}
Requires:       cmake(KF6Config) >= %{kf6_version}
Requires:       cmake(KF6CoreAddons) >= %{kf6_version}
Requires:       cmake(KF6XmlGui) >= %{kf6_version}
Requires:       cmake(Qt6Core) >= %{qt6_version}
Requires:       cmake(Qt6PrintSupport) >= %{qt6_version}
Requires:       cmake(Qt6Widgets) >= %{qt6_version}

%description    devel
This package contains the libraries and header files for developing
Okular generator plugins.

%install -a
# Use langpacks macro to auto-split translations
%find_lang %{name} --with-qt --all-name --with-man --with-html --generate-subpackages

%files -f %{name}.lang
%doc README.md
%doc %{_kf6_mandir}/man1/okular.1*
%license LICENSES/*
%{_kf6_applicationsdir}/okularApplication_*.desktop
%{_kf6_applicationsdir}/org.kde.okular.desktop
%{_kf6_appstreamdir}/org.kde.okular-*.metainfo.xml
%{_kf6_appstreamdir}/org.kde.okular.appdata.xml
%{_kf6_bindir}/okular
%{_kf6_iconsdir}/hicolor/*/apps/okular.png

%files part
%{_kf6_configkcfgdir}/okular.kcfg
%{_kf6_configkcfgdir}/okular_core.kcfg
%{_kf6_configkcfgdir}/pdfsettings.kcfg
%{_kf6_debugdir}/okular.categories
%{_kf6_libdir}/libOkular6Core.so.*
%dir %{_kf6_plugindir}/kf6/parts
%{_kf6_plugindir}/kf6/parts/okularpart.so
%dir %{_kf6_plugindir}/okular_generators
%{_kf6_plugindir}/okular_generators/okularGenerator_*.so
%{_kf6_sharedir}/okular/

%files mobile
%{_kf6_applicationsdir}/org.kde.mobile.okular_*.desktop
%{_kf6_applicationsdir}/org.kde.okular.kirigami.desktop
%{_kf6_appstreamdir}/org.kde.okular.kirigami.appdata.xml
%{_kf6_bindir}/okularkirigami
%{_kf6_qmldir}/org/kde/okular/

%files devel
%{_includedir}/okular/
%{_kf6_cmakedir}/Okular6/
%{_kf6_libdir}/libOkular6Core.so

%changelog
%autochangelog
