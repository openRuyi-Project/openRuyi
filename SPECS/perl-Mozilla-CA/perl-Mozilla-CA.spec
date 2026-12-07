# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-Mozilla-CA
Version:        20261204
Release:        %autorelease
Summary:        Mozilla's CA cert bundle in PEM format
License:        MPL-2.0
URL:            https://metacpan.org/dist/Mozilla-CA
#!RemoteAsset:  sha256:f945bd61c5188c36587981d89884f3c4d0e77f5eba759372da405eae71755966
Source0:        https://www.cpan.org/authors/id/L/LW/LWP/Mozilla-CA-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    perlmaker

# Use a CA bundle from ca-certificates-mozilla package
Patch2000:      2000-Mozilla-CA-20261204-Redirect-to-ca-certificates-bundle.patch

BuildOption(build):  INSTALLDIRS=vendor

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Test::More) >= 0.94
BuildRequires:  ca-certificates-mozilla

Requires:       ca-certificates-mozilla

%description
Mozilla::CA provides a copy of Mozilla's bundle of Certificate Authority
certificates in a form that can be consumed by modules and libraries based
on OpenSSL.

%files -f %{name}.files
%doc Changes maint README

%changelog
%autochangelog
