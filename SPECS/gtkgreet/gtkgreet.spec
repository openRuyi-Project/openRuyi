# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xiang'ao Liu <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gtkgreet
Version:        0.8
Release:        %autorelease
Summary:        GTK-based greeter for greetd
License:        GPL-3.0-only
URL:            https://sr.ht/~kennylevinsen/greetd/
VCS:            git:https://git.sr.ht/~kennylevinsen/gtkgreet
#!RemoteAsset:  sha256:e5c70219da191a60e2e009412603e05c36cee15bbbf7657dbbeaa1d21a692873
Source0:        https://git.sr.ht/~kennylevinsen/gtkgreet/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Dwerror=false
BuildOption(conf):  -Dlayershell=enabled
BuildOption(conf):  -Dman-pages=enabled

BuildRequires:  meson
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(gtk-layer-shell-0)
BuildRequires:  pkgconfig(json-c)
BuildRequires:  pkgconfig(scdoc)

Requires:       greetd

%description
gtkgreet is a GTK-based graphical greeter for greetd. It runs inside a
Wayland compositor that supports the layer-shell protocol, such as labwc.

%install -a
%find_lang %{name} --generate-subpackages

%files -f %{name}.lang
%doc README.md
%license LICENSE
%{_bindir}/gtkgreet
%{_mandir}/man1/gtkgreet.1*

%changelog
%autochangelog
