# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kiritake Kumi <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wireplumber
Version:        0.5.19
Release:        %autorelease
Summary:        Session and policy manager for PipeWire
License:        MIT
URL:            https://gitlab.freedesktop.org/pipewire/wireplumber
#!RemoteAsset:  sha256:f9454eae3a5a6ca903c05ead2a7e47d7d3957fb0ffac3ebb11d92842603ae80f
Source0:        https://gitlab.freedesktop.org/pipewire/wireplumber/-/archive/%{version}/wireplumber-%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Ddoc=disabled
BuildOption(conf):  -Delogind=disabled
BuildOption(conf):  -Dintrospection=enabled
BuildOption(conf):  -Dsystem-lua=true
BuildOption(conf):  -Dsystemd=enabled
BuildOption(conf):  -Dsystemd-user-service=true

BuildRequires:  dbus-tools
BuildRequires:  doxygen
BuildRequires:  gettext
BuildRequires:  meson >= 0.59.0
BuildRequires:  python3
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(gio-2.0) >= 2.68
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.68
BuildRequires:  pkgconfig(glib-2.0) >= 2.68
BuildRequires:  pkgconfig(gmodule-2.0) >= 2.68
BuildRequires:  pkgconfig(gobject-2.0) >= 2.68
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(libpipewire-0.3) >= 1.0.2
BuildRequires:  pkgconfig(libspa-0.2) >= 0.2
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(lua) >= 5.3
BuildRequires:  pkgconfig(systemd)
BuildRequires:  python3dist(lxml)

Requires:       pipewire

%description
WirePlumber manages devices, streams, and routing policy in a PipeWire session.
It includes the WirePlumber daemon, the wpctl and wpexec tools, and the shared
library, loadable modules, and introspection data used by its clients.

%package        devel
Summary:        Development files for WirePlumber
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers, GObject introspection metadata, and pkg-config data for applications
that use the WirePlumber library.

%install -a
install -d %{buildroot}%{_sysconfdir}/wireplumber/wireplumber.conf.d
%find_lang %{name} --generate-subpackages

%post
%systemd_user_post wireplumber.service

%preun
%systemd_user_preun wireplumber.service

%files -f %{name}.lang
%doc %{_docdir}/wireplumber/
%license LICENSE
%dir %{_sysconfdir}/wireplumber
%dir %{_sysconfdir}/wireplumber/wireplumber.conf.d
%{_bindir}/wireplumber
%{_bindir}/wpctl
%{_bindir}/wpexec
%{_datadir}/wireplumber/
%{_datadir}/bash-completion/completions/wpctl
%{_datadir}/zsh/site-functions/_wpctl
%{_userunitdir}/wireplumber.service
%{_userunitdir}/wireplumber@.service
%{_libdir}/girepository-1.0/Wp-0.5.typelib
%{_libdir}/libwireplumber-0.5.so.*
%{_libdir}/wireplumber-0.5/

%files devel
%{_includedir}/wireplumber-0.5/
%{_datadir}/gir-1.0/Wp-0.5.gir
%{_libdir}/libwireplumber-0.5.so
%{_libdir}/pkgconfig/wireplumber-0.5.pc

%changelog
%autochangelog
