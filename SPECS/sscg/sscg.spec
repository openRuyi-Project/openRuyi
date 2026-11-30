# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Yafen Fang <yafen@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sscg
Version:        4.0.4
Release:        %autorelease
Summary:        Simple Signed Certificate Generator
License:        GPL-3.0-or-later WITH cryptsetup-OpenSSL-exception
URL:            https://github.com/sgallagher/sscg
#!RemoteAsset:  sha256:e14004354d5654d48ca04957ea54037d372b9f54916135da988a9c8baa68d026
Source0:        https://github.com/sgallagher/sscg/archive/refs/tags/sscg-%{version}.tar.gz
BuildSystem:    meson

BuildOption(prep):  -n %{name}-%{name}-%{version} -p1

BuildRequires:  help2man
BuildRequires:  meson
BuildRequires:  openssl
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(popt)
BuildRequires:  pkgconfig(talloc)

%description
SSCG(Simple Signed Certificate Generator) makes it easy to generate usable and secure
"self-signed" certificates. The certificates created by this tool are generated in a way
so as to create a CA certificate that can be safely imported into a client machine to trust
the service certificate without needing to set up a full PKI environment and without exposing
the machine to a risk of false signatures from the service certificate.

%files
%doc README.md
%license COPYING
%{_bindir}/sscg
%{_mandir}/man8/sscg.8*

%changelog
%autochangelog
