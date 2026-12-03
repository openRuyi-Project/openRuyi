# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Yafen Fang <yafen@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 0

%global glib_version 2.56.0

Name:           gdk-pixbuf
Version:        2.44.8
Release:        %autorelease
Summary:        An image loading library
License:        LGPL-2.1-or-later
URL:            https://gitlab.gnome.org/GNOME/gdk-pixbuf
#!RemoteAsset:  sha256:919f529512961a12e81cd4b4b466a48c3933469e7f9a310c6513cd4fb252ba3c
Source0:        https://download.gnome.org/sources/gdk-pixbuf/2.44/gdk-pixbuf-%{version}.tar.xz
BuildSystem:    meson

BuildOption(conf):  -Dgtk_doc=true
BuildOption(conf):  -Dman=true
BuildOption(conf):  -Dothers=enabled
BuildOption(conf):  -Dandroid=disabled
BuildOption(conf):  -Dglycin=disabled
BuildOption(conf):  -Dpng=enabled
BuildOption(conf):  -Djpeg=enabled
BuildOption(conf):  -Dtiff=enabled
%if %{with tests}
BuildOption(conf):  -Dinstalled_tests=true
%else
BuildOption(conf):  -Dinstalled_tests=false
%endif

BuildRequires:  docbook-xsl
BuildRequires:  gettext
BuildRequires:  pkgconfig(gi-docgen)
BuildRequires:  pkgconfig(gio-2.0) >= %{glib_version}
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  libxslt
BuildRequires:  meson
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  shared-mime-info
BuildRequires:  python3dist(docutils)

# Lack of this will result in a report:
# This may indicate that pixbuf loaders or the mime database could not be found.
# and then core dumped.
Requires:       shared-mime-info

%description
gdk-pixbuf is an image loading library that can be extended by loadable
modules for new image formats. It is used by toolkits such as GTK+ or
clutter.

%package        devel
Summary:        Development files for gdk-pixbuf
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       glib-devel%{?_isa} >= %{glib_version}

%description    devel
This package contains the libraries and header files that are needed
for writing applications that are using gdk-pixbuf.

%if %{with tests}
%package        tests
Summary:        Tests for the %{name} package
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tests
The %{name}-tests package contains tests that can be used to verify
the functionality of the installed %{name} package.
%endif

%install -a
%find_lang %{name} --generate-subpackages

%transfiletriggerin -- %{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders
gdk-pixbuf-query-loaders --update-cache

%transfiletriggerpostun -- %{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders
gdk-pixbuf-query-loaders --update-cache

%files -f %{name}.lang
%license COPYING
%doc NEWS README.md
%{_libdir}/libgdk_pixbuf-2.0.so.*
%{_libdir}/girepository-1.0
%dir %{_libdir}/gdk-pixbuf-2.0
%dir %{_libdir}/gdk-pixbuf-2.0/2.10.0
%dir %{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders
%{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders/*.so
%ghost %{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders.cache
%{_bindir}/gdk-pixbuf-query-loaders
%{_bindir}/gdk-pixbuf-thumbnailer
%{_datadir}/thumbnailers/
%{_mandir}/man1/gdk-pixbuf-query-loaders.1*

%files devel
%dir %{_includedir}/gdk-pixbuf-2.0
%{_includedir}/gdk-pixbuf-2.0/gdk-pixbuf
%{_libdir}/libgdk_pixbuf-2.0.so
%{_libdir}/pkgconfig/gdk-pixbuf-2.0.pc
%{_bindir}/gdk-pixbuf-csource
%{_bindir}/gdk-pixbuf-pixdata
%{_datadir}/gir-1.0/
%{_mandir}/man1/gdk-pixbuf-csource.1*
%doc %{_datadir}/doc/gdk-pixbuf/
%doc %{_datadir}/doc/gdk-pixdata/

%if %{with tests}
%files tests
%dir %{_libexecdir}/installed-tests
%{_libexecdir}/installed-tests/gdk-pixbuf/
%dir %{_datadir}/installed-tests
%{_datadir}/installed-tests/gdk-pixbuf/
%endif

%changelog
%autochangelog
