# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           exfatprogs
Version:        1.4.5
Release:        %autorelease
Summary:        Userspace utilities for exFAT filesystems
License:        GPL-2.0-only
URL:            https://github.com/exfatprogs/exfatprogs
#!RemoteAsset:  sha256:7f2c8aa42e8c416326573e3b77f4c9984917d037a2158d24123f88d412956680
Source:         https://github.com/exfatprogs/exfatprogs/archive/refs/tags/%{version}.tar.gz
BuildSystem:    autotools

BuildOption(conf):  --enable-shared=yes
BuildOption(conf):  --enable-static=no

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig(blkid)

%description
Utilities for creating, checking, and repairing exFAT filesystems.
This package contains the command-line tools.

%conf -p
autoreconf -vif

%files
%doc README.md
%doc %{_docdir}/exfatprogs/upcase-*.txt
%license COPYING
%{_bindir}/chdosattr
%{_bindir}/lsdosattr
%{_libexecdir}/exfat-uctbl2bin.sh
%{_sbindir}/dump.exfat
%{_sbindir}/exfat2img
%{_sbindir}/exfatlabel
%{_sbindir}/fsck.exfat
%{_sbindir}/mkfs.exfat
%{_sbindir}/tune.exfat
%{_mandir}/man1/chdosattr.1*
%{_mandir}/man1/lsdosattr.1*
%{_mandir}/man8/dump.exfat.*
%{_mandir}/man8/exfat2img.*
%{_mandir}/man8/exfatlabel.*
%{_mandir}/man8/fsck.exfat.*
%{_mandir}/man8/mkfs.exfat.*
%{_mandir}/man8/tune.exfat.*

%changelog
%autochangelog
