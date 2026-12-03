# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sed
Version:        4.10
Release:        %autorelease
Summary:        A Stream-Oriented Non-Interactive Text Editor
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/sed/
VCS:            git:https://https.git.savannah.gnu.org/git/sed.git
#!RemoteAsset:  sha256:b8e72182b2ec96a3574e2998c47b7aaa64cc20ce000d8e9ac313cc07cecf28c7
Source0:        https://ftpmirror.gnu.org/gnu/sed/sed-%{version}.tar.xz
BuildSystem:    autotools

BuildOption(conf):  --without-included-regex

BuildRequires:  pkgconfig(libacl)
BuildRequires:  pkgconfig(libselinux)

%description
Sed takes text input, performs one or more operations on it, and
outputs the modified text. Sed is typically used for extracting parts
of a file using pattern matching or  for substituting multiple
occurrences of a string within a file.

%install -a
%find_lang %{name} --generate-subpackages

%files
%license COPYING*
%doc AUTHORS BUGS NEWS README* THANKS
%{_bindir}/sed
%{_mandir}/man*/*
%{_infodir}/sed.info*

%changelog
%autochangelog
