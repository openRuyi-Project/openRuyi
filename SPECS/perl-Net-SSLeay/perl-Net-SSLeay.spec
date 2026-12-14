# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# CPAN developer release
%global cpan_version 1.97_01

Name:           perl-Net-SSLeay
Version:        1.97~01
Release:        %autorelease
Summary:        Perl bindings for OpenSSL and LibreSSL
License:        Artistic-2.0
URL:            https://metacpan.org/dist/Net-SSLeay
#!RemoteAsset:  sha256:1b6463d0a5b736ecda393310c5e4bd05508314937117b7f49b4c90ecf1a46cde
Source0:        https://www.cpan.org/authors/id/C/CH/CHRISN/Net-SSLeay-%{cpan_version}.tar.gz
BuildSystem:    perlmaker

BuildOption(prep):  -n Net-SSLeay-%{cpan_version}
BuildOption(build):  INSTALLDIRS=vendor OPTIMIZE="%{optflags}"

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl-devel
BuildRequires:  perl(base)
BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(English)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(File::Basename)
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(MIME::Base64)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(SelectSaver)
BuildRequires:  perl(Socket)
BuildRequires:  perl(Storable)
BuildRequires:  perl(Test::Builder)
BuildRequires:  perl(Test::More) >= 0.60_01
BuildRequires:  pkgconfig(openssl)

%description
This module provides Perl bindings for libssl (an SSL/TLS API) and
libcrypto (a cryptography API).

%files -f %{name}.files
%doc Changes CONTRIBUTING.md Credits QuickRef README README.OSX README.VMS README.Win32

%changelog
%autochangelog
