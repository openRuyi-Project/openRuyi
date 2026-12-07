# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-IO-Compress-Lzma
Version:        2.225
Release:        %autorelease
Summary:        Write lzma files/buffers
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/IO-Compress-Lzma
#!RemoteAsset:  sha256:bf3fb4b4b20a9cac8c1c85f3ae678a6117df16b59b62b8ffdd0ab2752ea3d4ba
Source0:        https://www.cpan.org/authors/id/P/PM/PMQS/IO-Compress-Lzma-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl(Compress::Raw::Lzma) >= 2.225
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(IO::Compress::Base) >= 2.225
BuildRequires:  perl(IO::Uncompress::Base) >= 2.225

Requires:       perl(Compress::Raw::Lzma) >= 2.225
Requires:       perl(IO::Compress::Base) >= 2.225
Requires:       perl(IO::Uncompress::Base) >= 2.225

%description
This module provides a Perl interface that allows writing lzma compressed
data to files or buffer.

%files -f %{name}.files
%doc Changes README

%changelog
%autochangelog
