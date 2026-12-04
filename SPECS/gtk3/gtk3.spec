# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global bin_version 3.0.0

%bcond check 1
%bcond doc 0
# Install the upstream tests.
%bcond tests 0

Name:           gtk3
Version:        3.24.52
Release:        %autorelease
Summary:        GTK+ graphical user interface library
License:        LGPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://gitlab.gnome.org/GNOME/gtk
#!RemoteAsset:  sha256:80931fa472a77b9a164f6740e3c0b444fac6770054632d35a7ff9d679e5e7b9f
Source0:        https://download.gnome.org/sources/gtk/3.24/gtk-%{version}.tar.xz

BuildSystem:    meson

# https://gitlab.gnome.org/GNOME/gtk/-/merge_requests/9716
Patch1000:      1000-a11y-fix-treeview-focus-test.patch
# https://gitlab.gnome.org/GNOME/gtk/-/issues/1789
Patch2000:      2000-reftests-disable-entry-transitions-in-sizegroup-test.patch

BuildOption(conf):  -Dbuiltin_immodules=wayland,waylandgtk
BuildOption(conf):  -Dxinerama=yes
BuildOption(conf):  -Dprint_backends=cups,file
BuildOption(conf):  -Dbroadway_backend=false
BuildOption(conf):  -Dcolord=yes
BuildOption(conf):  -Dtracker3=true
BuildOption(conf):  -Dgtk_doc=%{?with_doc:true}%{!?with_doc:false}
BuildOption(conf):  -Dman=%{?with_doc:true}%{!?with_doc:false}
%if %{with check} || %{with tests}
BuildOption(conf):  -Dtests=true
%else
BuildOption(conf):  -Dtests=false
%endif
BuildOption(conf):  -Dinstalled_tests=%{?with_tests:true}%{!?with_tests:false}
BuildOption(conf):  -Dprofiler=false

BuildRequires:  meson >= 0.60.0
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  pkgconfig(glib-2.0) >= 2.57.2
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(pango) >= 1.41.0
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2) >= 2.7.1
BuildRequires:  pkgconfig(fribidi) >= 0.19.7
BuildRequires:  pkgconfig(harfbuzz) >= 0.9
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(cairo) >= 1.14.0
BuildRequires:  pkgconfig(cairo-gobject)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0) >= 2.30.0
BuildRequires:  pkgconfig(atk) >= 2.35.1
BuildRequires:  pkgconfig(atk-bridge-2.0)
BuildRequires:  pkgconfig(epoxy) >= 1.4
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(cups)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xrandr) >= 1.5.0
BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(wayland-client) >= 1.14.91
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.17
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(colord)
BuildRequires:  pkgconfig(tracker-sparql-3.0)
%if %{with check}
BuildRequires:  adwaita-icon-theme
BuildRequires:  dbus-tools
BuildRequires:  librsvg >= 2.63.4
BuildRequires:  fonts-dejavu
BuildRequires:  xwayland-run
%endif
%if %{with doc}
BuildRequires:  gtk-doc
%endif

Requires:       hicolor-icon-theme

%description
GTK+ is a multi-platform toolkit for creating graphical user interfaces.

%package        devel
Summary:        Development files for GTK+
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Development files for GTK+.

%if %{with tests}
%package        tests
Summary:        Tests for the %{name} package
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tests
Tests for gtk3.
%endif

%install -a
cp gdk/COPYING gdk/COPYING.LGPL-2.1
touch %{buildroot}%{_libdir}/gtk-3.0/%{bin_version}/immodules.cache
mkdir -p %{buildroot}%{_sysconfdir}/gtk-3.0
mkdir -p %{buildroot}%{_libdir}/gtk-3.0/modules
mkdir -p %{buildroot}%{_libdir}/gtk-3.0/immodules

%find_lang gtk30 --all-name --generate-subpackages

%check
%if %{with check}
GDK_BACKEND=x11 LIBGL_ALWAYS_SOFTWARE=1 \
    dbus-run-session -- xwfb-run -- %{shrink:%meson_test --timeout-multiplier 4}
%endif

%transfiletriggerin -- %{_libdir}/gtk-3.0/%{bin_version}/immodules
%{_bindir}/gtk-query-immodules-3.0 --update-cache &>/dev/null || :

%transfiletriggerpostun -- %{_libdir}/gtk-3.0/%{bin_version}/immodules
%{_bindir}/gtk-query-immodules-3.0 --update-cache &>/dev/null || :

%files -f gtk30.lang
%doc NEWS README.md
%license COPYING
%license gdk/COPYING.LGPL-2.1
%{_bindir}/gtk-query-immodules-3.0*
%{_bindir}/gtk-launch
%{_libdir}/libgtk-3.so.0*
%{_libdir}/libgdk-3.so.0*
%{_libdir}/libgailutil-3.so.0*
%dir %{_libdir}/gtk-3.0
%dir %{_libdir}/gtk-3.0/%{bin_version}
%dir %{_libdir}/gtk-3.0/%{bin_version}/immodules
%{_libdir}/gtk-3.0/%{bin_version}/printbackends
%{_libdir}/gtk-3.0/modules
%{_libdir}/gtk-3.0/immodules
%{_datadir}/themes/Default
%{_datadir}/themes/Emacs
%{_libdir}/girepository-1.0/Gtk-3.0.typelib
%{_libdir}/girepository-1.0/Gdk-3.0.typelib
%{_libdir}/girepository-1.0/GdkX11-3.0.typelib
%ghost %{_libdir}/gtk-3.0/%{bin_version}/immodules.cache
%{_datadir}/glib-2.0/schemas/*.xml
%dir %{_datadir}/gtk-3.0
%{_datadir}/gtk-3.0/emoji/
%{_bindir}/gtk-update-icon-cache
%{_libdir}/gtk-3.0/%{bin_version}/immodules/im-*.so
%config(noreplace) %{_sysconfdir}/gtk-3.0/im-multipress.conf

%files devel
%{_libdir}/lib*.so
%{_includedir}/gail-3.0/
%{_includedir}/gtk-3.0/
%{_datadir}/aclocal/gtk-3.0.m4
%{_libdir}/pkgconfig/gail-3.0.pc
%{_libdir}/pkgconfig/gdk-3.0.pc
%{_libdir}/pkgconfig/gdk-wayland-3.0.pc
%{_libdir}/pkgconfig/gdk-x11-3.0.pc
%{_libdir}/pkgconfig/gtk+-3.0.pc
%{_libdir}/pkgconfig/gtk+-unix-print-3.0.pc
%{_libdir}/pkgconfig/gtk+-wayland-3.0.pc
%{_libdir}/pkgconfig/gtk+-x11-3.0.pc
%{_bindir}/gtk3-*
%{_bindir}/gtk-builder-tool
%{_bindir}/gtk-encode-symbolic-svg
%{_bindir}/gtk-query-settings
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/*/apps/*.png
%{_datadir}/gettext/
%{_datadir}/gir-1.0
%{_datadir}/gtk-3.0/gtkbuilder.rng
%{_datadir}/gtk-3.0/valgrind/

%if %{with tests}
%files tests
%{_libexecdir}/installed-tests/
%{_datadir}/installed-tests/
%endif

%changelog
%autochangelog
