# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: nigi4 <3236427969@qq.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           cloc
Version:        2.12
Release:        %autorelease
Summary:        Count lines of source code
# The standalone script includes Regexp::Common (Artistic 2.0 option)
# and code from Algorithm::Diff and Win32::Autoglob (Perl terms).
License:        GPL-2.0-or-later AND Artistic-2.0 AND (GPL-1.0-or-later OR Artistic-1.0-Perl)
URL:            https://github.com/AlDanial/cloc
VCS:            git:https://github.com/AlDanial/cloc.git
#!RemoteAsset:  sha256:e49b2ccad4c9c80e0c3f2a5c662c4097c73faf9867607a892f8e4c6dd1c7d861
Source0:        https://github.com/AlDanial/cloc/archive/refs/tags/v%{version}.tar.gz#/cloc-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  perl
BuildRequires:  perl(Test::More)
BuildRequires:  make
BuildRequires:  unzip
BuildRequires:  /usr/bin/pod2man
BuildRequires:  /usr/bin/podchecker
Requires:       perl

%description
cloc counts blank lines, comment lines, and physical
lines of source code in many programming languages.

%prep
%autosetup
sed -i '1c#!/usr/bin/perl' cloc

%build
%make_build -C Unix man

%install
install -Dm755 cloc %{buildroot}%{_bindir}/cloc
install -Dm644 Unix/cloc.1 %{buildroot}%{_mandir}/man1/cloc.1

%check
# Run the upstream language tests against the standalone script.
(cd Unix && perl t/00_C.t)

test "$(%{buildroot}%{_bindir}/cloc --version)" = "%{version}"

echo 'print(42)' > sample.py
%{buildroot}%{_bindir}/cloc --csv --quiet sample.py > result.csv
grep -Fx '1,Python,0,0,1' result.csv

%files
%license LICENSE
%doc README.md
%{_bindir}/cloc
%{_mandir}/man1/cloc.1*

%changelog
%autochangelog
