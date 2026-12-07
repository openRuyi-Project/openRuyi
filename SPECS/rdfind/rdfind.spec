# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Yafen Fang <yafen@iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rdfind
Version:        1.8.0
Release:        %autorelease
Summary:        Find duplicate files utility
License:        GPL-2.0-or-later
URL:            https://rdfind.pauldreik.se/
VCS:            git:https://github.com/pauldreik/rdfind
#!RemoteAsset:  sha256:6651603138cb91872d3e1628af5b89992f1937a86201645e8387fa42f98bc206
Source0:        https://github.com/pauldreik/rdfind/archive/refs/tags/releases/%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  CXXFLAGS="%{optflags} -std=gnu++17"

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  m4
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig(nettle)

%description
Rdfind is a program that finds duplicate files. It is useful for compressing
backup directories or just finding duplicate files. It compares files based on
their content, NOT on their file names.

%conf -p
autoreconf -vif

%files
%license COPYING LICENSE
%doc AUTHORS ChangeLog
%{_bindir}/rdfind
%{_mandir}/man1/rdfind.1*

%changelog
%autochangelog
