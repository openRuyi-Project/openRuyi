# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pango
Version:        1.58.2
Release:        %autorelease
Summary:        System for layout and rendering of internationalized text
License:        LGPL-2.0-or-later
URL:            https://www.pango.org/
VCS:            git:https://gitlab.gnome.org/GNOME/pango
#!RemoteAsset:  sha256:342385b6ca3b7c73455d7c80a13b7dbe4489e00bc3bd4c5bd6ed4dce421e374a
Source0:        https://download.gnome.org/sources/pango/1.58/pango-%{version}.tar.xz
BuildSystem:    meson

BuildOption(conf):  -Dintrospection=enabled
BuildOption(conf):  -Dlibthai=enabled
BuildOption(conf):  -Dxft=enabled

BuildRequires:  meson >= 1.2.0
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(cairo) >= 1.18.0
BuildRequires:  pkgconfig(fontconfig) >= 2.17.0
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fribidi) >= 1.0.6
BuildRequires:  pkgconfig(gio-2.0) >= 2.88
BuildRequires:  pkgconfig(glib-2.0) >= 2.88
BuildRequires:  pkgconfig(gobject-2.0) >= 2.88
BuildRequires:  pkgconfig(gobject-introspection-1.0) >= 1.83.2
BuildRequires:  pkgconfig(harfbuzz) >= 11.0.0
BuildRequires:  pkgconfig(libthai) >= 0.1.9
BuildRequires:  pkgconfig(xft) >= 2.0.0
BuildRequires:  pkgconfig(xrender)

%description
Pango is a library for laying out and rendering of text, with an emphasis
on internationalization. Pango can be used anywhere that text layout is needed,
though most of the work on Pango so far has been done in the context of the
GTK+ widget toolkit. Pango forms the core of text and font handling for GTK+.

Pango is designed to be modular; the core Pango layout engine can be used
with different font backends.

The integration of Pango with Cairo provides a complete solution with high
quality text handling and graphics rendering.

%package        devel
Summary:        Development files for pango
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The pango-devel package includes the header files for the pango package.

%check
# Run the Unicode and layout primitives independently of the installed fonts.
%meson_test testboundaries_ucd testscript testmatrix testtabs

%files
%doc NEWS README.md
%license COPYING
%{_libdir}/libpango*-*.so.*
%{_bindir}/pango-list
%{_bindir}/pango-segmentation
%{_bindir}/pango-view
%{_libdir}/girepository-1.0/Pango-1.0.typelib
%{_libdir}/girepository-1.0/PangoCairo-1.0.typelib
%{_libdir}/girepository-1.0/PangoFc-1.0.typelib
%{_libdir}/girepository-1.0/PangoFT2-1.0.typelib
%{_libdir}/girepository-1.0/PangoOT-1.0.typelib
%{_libdir}/girepository-1.0/PangoXft-1.0.typelib

%files devel
%{_libdir}/libpango*.so
%{_includedir}/*
%{_libdir}/pkgconfig/pango.pc
%{_libdir}/pkgconfig/pangocairo.pc
%{_libdir}/pkgconfig/pangofc.pc
%{_libdir}/pkgconfig/pangoft2.pc
%{_libdir}/pkgconfig/pangoot.pc
%{_libdir}/pkgconfig/pangoxft.pc
%{_datadir}/gir-1.0/Pango-1.0.gir
%{_datadir}/gir-1.0/PangoCairo-1.0.gir
%{_datadir}/gir-1.0/PangoFc-1.0.gir
%{_datadir}/gir-1.0/PangoFT2-1.0.gir
%{_datadir}/gir-1.0/PangoOT-1.0.gir
%{_datadir}/gir-1.0/PangoXft-1.0.gir

%changelog
%autochangelog
