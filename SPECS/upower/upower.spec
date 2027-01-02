# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 0

Name:           upower
Version:        1.91.5
Release:        %autorelease
Summary:        Power Management Service
License:        GPL-2.0-or-later
URL:            https://gitlab.freedesktop.org/upower/upower
#!RemoteAsset:  sha256:c465a1c7fc05d00ac2bc7321c19b9b7e479410d8392bd7eb3e714275729629fd
Source0:        https://gitlab.freedesktop.org/upower/upower/-/archive/v%{version}/upower-v%{version}.tar.bz2
BuildSystem:    meson

BuildOption(conf):  -Dman=true
BuildOption(conf):  -Dintrospection=enabled
BuildOption(conf):  -Didevice=disabled
BuildOption(conf):  -Dgtk-doc=true
%if %{with tests}
BuildOption(conf):  -Dinstalled_tests=true
%else
BuildOption(conf):  -Dinstalled_tests=false
%endif

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  pkgconfig(glib-2.0) >= 2.6.0
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  polkit-devel
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  systemd-rpm-macros
BuildRequires:  gtk-doc

%if %{with tests}
Requires:       python3dist(dbus-python)
Requires:       python3dist(packaging)
Requires:       python3dist(pygobject)
Requires:       python3dist(python-dbusmock)
Requires:       %{_bindir}/umockdev-wrapper
Requires:       %{_libdir}/girepository-1.0/UMockdev-1.0.typelib
%endif

%description
UPower (formerly DeviceKit-power) provides a daemon, API and command
line tools for managing power devices attached to the system.

%package        devel
Summary:        Headers and libraries for UPower
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers and libraries for UPower.

%install -a
%if %{with tests}
mkdir -p %{buildroot}%{_libexecdir}/installed-tests
mv %{buildroot}%{_libexecdir}/upower %{buildroot}%{_libexecdir}/installed-tests/
# Keep the test descriptor consistent with the existing installed-test layout.
sed -i 's@^Exec=%{_libexecdir}/upower/@Exec=%{_libexecdir}/installed-tests/upower/@' \
    %{buildroot}%{_datadir}/installed-tests/upower/upower-integration.test
%endif

%find_lang %{name} --generate-subpackages

%post
%systemd_post upower.service

%preun
%systemd_preun upower.service

%postun
%systemd_postun_with_restart upower.service

%check
# skip tests as it needs dus.

%files -f %{name}.lang
%license COPYING
%doc NEWS AUTHORS HACKING.md README.md
%dir %{_sysconfdir}/UPower
%config %{_sysconfdir}/UPower/UPower.conf
%{_sysconfdir}/UPower/UPower.conf.d/README.md
%{_bindir}/upower
%{_libexecdir}/upowerd
%{_datadir}/dbus-1/system.d/*.conf
%{_datadir}/dbus-1/system-services/*.service
%{_datadir}/polkit-1/actions/org.freedesktop.upower.policy
%{_datadir}/polkit-1/rules.d/org.freedesktop.upower.rules
%{_datadir}/zsh/
%{_udevrulesdir}/*.rules
%{_udevhwdbdir}/*.hwdb
%{_unitdir}/*.service
%{_mandir}/man1/*
%{_mandir}/man7/*
%{_mandir}/man8/*
%ghost %dir %{_localstatedir}/lib/upower
%{_libdir}/libupower-glib.so.3*
%{_libdir}/girepository-1.0/*.typelib
%if %{with tests}
%dir %{_datadir}/installed-tests
%{_datadir}/installed-tests/upower/
%dir %{_libexecdir}/installed-tests
%{_libexecdir}/installed-tests/upower/
%endif

%files devel
%dir %{_includedir}/libupower-glib
%{_includedir}/libupower-glib/up-*.h
%{_includedir}/libupower-glib/upower.h
%{_libdir}/libupower-glib.so
%{_libdir}/pkgconfig/upower-glib.pc
%{_datadir}/dbus-1/interfaces/*.xml
%{_datadir}/gir-1.0/*.gir
%dir %{_datadir}/gtk-doc
%dir %{_datadir}/gtk-doc/html/UPower
%{_datadir}/gtk-doc/html/UPower/*

%changelog
%autochangelog
