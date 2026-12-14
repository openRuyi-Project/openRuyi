# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 1

Name:           gzip
Version:        1.15
Release:        %autorelease
Summary:        GNU Zip Compression Utilities
License:        GPL-3.0-or-later AND GFDL-1.3-no-invariants-or-later
URL:            https://www.gnu.org/software/gzip/
VCS:            git:https://https.git.savannah.gnu.org/git/gzip.git
#!RemoteAsset:  sha256:9aa0cc780dec156b8282844833b342ab7cb08c25d2cd9a1869cdd0df31deff48
Source:         https://ftpmirror.gnu.org/gnu/%{name}/%{name}-%{version}.tar.xz
BuildSystem:    autotools

%if %{without tests}
# Keep zless in builds without the pager.
BuildOption(conf):  ac_cv_prog_LESS="less"
%endif

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  texinfo
%if %{with tests}
BuildRequires:  less
%endif

%patchlist
# https://git.savannah.gnu.org/cgit/gzip.git/commit/?id=3c44961ec300520b115a9055c30c1169bd29273e
1000-speed-up-single-byte-repeats.patch
# Remove the update date from the gzip manual.
2000-manpage-no-date.patch

%description
Gzip reduces the size of the named files using Lempel-Ziv coding LZ77.
Whenever possible, each file is replaced by one with the extension .gz,
while keeping the same ownership modes and access and modification
times.

%if %{without tests}
%check
%endif

%files
%license COPYING
%doc README AUTHORS ChangeLog TODO NEWS THANKS
%{_bindir}/gunzip
%{_bindir}/gzexe
%{_bindir}/gzip
%{_bindir}/uncompress
%{_bindir}/zcat
%{_bindir}/zcmp
%{_bindir}/zdiff
%{_bindir}/zegrep
%{_bindir}/zfgrep
%{_bindir}/zforce
%{_bindir}/zgrep
%{_bindir}/zless
%{_bindir}/zmore
%{_bindir}/znew
%{_infodir}/gzip.info*
%{_mandir}/man1/gunzip.1*
%{_mandir}/man1/gzexe.1*
%{_mandir}/man1/gzip.1*
%{_mandir}/man1/zcat.1*
%{_mandir}/man1/zcmp.1*
%{_mandir}/man1/zdiff.1*
%{_mandir}/man1/zforce.1*
%{_mandir}/man1/zgrep.1*
%{_mandir}/man1/zless.1*
%{_mandir}/man1/zmore.1*
%{_mandir}/man1/znew.1*

%changelog
%autochangelog
