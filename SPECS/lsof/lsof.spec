# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lsof
Version:        4.99.7
Release:        %autorelease
Summary:        A tool for listing open files
License:        Sendmail and LGPL-2.1-or-later and Zlib
URL:            https://lsof.readthedocs.io/en/latest/
VCS:            git:https://github.com/lsof-org/lsof
#!RemoteAsset:  sha256:4a10391aab0b8ce1f539e82a1966693b2a6cf225972a6504ebb7ec4fa71675de
Source0:        https://github.com/lsof-org/lsof/releases/download/%{version}/lsof-%{version}.tar.gz
BuildSystem:    autotools

Patch2000:      2000-skip-LTlock-test-in-package-builds.patch

BuildOption(conf):  --disable-static
BuildOption(conf):  --enable-security
BuildOption(conf):  --enable-no-sock-security
BuildOption(conf):  --with-libtirpc
BuildOption(conf):  --with-selinux
BuildOption(conf):  --disable-liblsof

BuildRequires:  pkgconfig(libtirpc)
BuildRequires:  pkgconfig(libselinux)
BuildRequires:  groff

%description
lsof is a Unix administrative tool that displays information about files
open to processes. It runs on many Unix dialects.

%build -a
soelim -r Lsof.8 > lsof.1

%install -a
install -m 0644 lsof.1 -D %{buildroot}%{_mandir}/man1/lsof.1
rm -rf %{buildroot}%{_mandir}/man8/lsof.8*

%files
%doc 00CREDITS 00README 00FAQ 00LSOF-L 00QUICKSTART
%license COPYING
%{_bindir}/lsof
%{_mandir}/man1/lsof.1*

%changelog
%autochangelog
