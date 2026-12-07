# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-Sub-Exporter
Version:        0.992
Release:        %autorelease
Summary:        Sophisticated exporter for custom-built routines
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/Sub-Exporter
#!RemoteAsset:  sha256:31d1b7016390528f3ed2cda379f4026a4e7fbad2aa40c8c9a1808961bf642c67
Source0:        https://www.cpan.org/authors/id/R/RJ/RJBS/Sub-Exporter-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl >= 5.12.0
BuildRequires:  perl(base)
BuildRequires:  perl(Carp)
BuildRequires:  perl(Data::OptList) >= 0.100
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.78
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(lib)
BuildRequires:  perl(overload)
BuildRequires:  perl(Params::SomeUtil) >= 0.14
BuildRequires:  perl(strict)
BuildRequires:  perl(Sub::Install) >= 0.92
BuildRequires:  perl(subs)
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(warnings)

Requires:       perl(Data::OptList) >= 0.100
Requires:       perl(Params::SomeUtil) >= 0.14
Requires:       perl(Sub::Install) >= 0.92

# don't use cpan2spec's description.
%description
Sub::Exporter provides a sophisticated alternative to Exporter.pm. It allows
for renaming, currying/sub-generation, and other cool stuff.

%files -f %{name}.files
%doc Changes README
%license LICENSE

%changelog
%autochangelog
