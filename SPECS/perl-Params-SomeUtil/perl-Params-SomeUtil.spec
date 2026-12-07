# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# perl.prov mistakes the split `package Params::Util;` hook's `$VERSION = 1.07`
# for Params::SomeUtil's version; override with the real module version below.
%global __provides_exclude ^perl\\(Params::SomeUtil\\)

Name:           perl-Params-SomeUtil
Version:        1.12
Release:        %autorelease
Summary:        Simple, compact and correct param-checking functions
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Params-SomeUtil
VCS:            git:https://github.com/uperl/Params-SomeUtil.git
#!RemoteAsset:  sha256:ca61027a5c7f9ce2e31285c67a0bdc4f052c62051adfb7406d79ea0f23e5c1f0
Source0:        https://www.cpan.org/authors/id/P/PL/PLICEASE/Params-SomeUtil-%{version}.tar.gz
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor OPTIMIZE="%{optflags}"

BuildRequires:  make
BuildRequires:  perl-devel
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl >= 5.5.30
BuildRequires:  perl(DynaLoader)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::CBuilder) >= 0.27
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.52
BuildRequires:  perl(File::Spec) >= 0.80
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(File::Temp)
BuildRequires:  perl(overload)
BuildRequires:  perl(Scalar::Util) >= 1.18
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More) >= 0.87
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

Provides:       perl(Params::SomeUtil) = %{version}

Requires:       perl(Scalar::Util) >= 1.18

%description
Params::SomeUtil provides a basic set of importable functions that make
checking parameters easier. This module is a fork of Params::Util 1.07
with additional bug fixes.

%install -a
# Make the installed XS shared object writable so brp-strip can strip it.
find %{buildroot}%{perl_vendorarch} -type f -name '*.so' -exec chmod 0755 {} +

%files -f %{name}.files
%doc Changes README.md
%license LICENSE

%changelog
%autochangelog
