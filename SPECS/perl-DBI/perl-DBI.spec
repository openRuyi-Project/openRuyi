# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-DBI
Version:        1.656
Release:        %autorelease
Summary:        Database independent interface for Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/DBI
#!RemoteAsset:  sha256:ab5f2b9aef00951ed4598723d6131a00b03e68193478dd5e5f211015520a6ef0
Source0:        https://www.cpan.org/authors/id/H/HM/HMBRAND/DBI-%{version}.tgz
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor OPTIMIZE="%{optflags}"

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl >= 5.8.1
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Test::Simple) >= 0.90
BuildRequires:  perl-devel
BuildRequires:  perl(Module::Load) >= 0.22
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(XSLoader)

%description
The DBI is a database access module for the Perl programming language.
It defines a set of methods, variables, and conventions that provide a
consistent database interface, independent of the actual database
being used.

%files -f %{name}.files
%doc ChangeLog Driver.xst README.md

%changelog
%autochangelog
