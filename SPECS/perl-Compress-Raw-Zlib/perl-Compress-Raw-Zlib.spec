# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-Compress-Raw-Zlib
Version:        2.226
Release:        %autorelease
Summary:        Low-Level Interface to zlib or zlib-ng compression library
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/Compress-Raw-Zlib
#!RemoteAsset:  sha256:80dc104a733976eba40dbe9272cd32ebf183195204e0bdd30e214a37d2ac42cb
Source0:        https://www.cpan.org/authors/id/P/PM/PMQS/Compress-Raw-Zlib-%{version}.tar.gz
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor OPTIMIZE="%{optflags}"

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl(ExtUtils::MakeMaker)

%description
The Compress::Raw::Zlib module provides a Perl interface to the zlib or zlib-
ng compression libraries (see "SEE ALSO" for details about where to get
zlib or zlib-ng).

%files -f %{name}.files
%doc Changes README SECURITY.md

%changelog
%autochangelog
