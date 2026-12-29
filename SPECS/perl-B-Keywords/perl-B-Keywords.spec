# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-B-Keywords
Version:        1.30
Release:        %autorelease
Summary:        Lists of reserved barewords and symbol names
License:        GPL-2.0-only OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/B-Keywords
#!RemoteAsset:  sha256:f40bf9b1719854ee97eada2ba81a2603a5c9c9a17066492585f3686f7ce8cf7f
Source0:        https://www.cpan.org/authors/id/R/RU/RURBAN/B-Keywords-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl(B)
BuildRequires:  perl(ExtUtils::MakeMaker)

%description
B::Keywords supplies several arrays of exportable keywords: @Scalars,
  @Arrays, @Hashes, @Filehandles, @Symbols, @Functions, @Barewords,
  @BarewordsExtra, @TieIOMethods, @UNIVERSALMethods and @ExporterSymbols.

%files -f %{name}.files
%doc Changes README

%changelog
%autochangelog
