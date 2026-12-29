# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ksh
Version:        1.0.10
Release:        %autorelease
Summary:        AT&T KornShell 93u+m implementation
License:        EPL-2.0 AND BSD-3-Clause
URL:            https://github.com/ksh93/ksh
#!RemoteAsset:  sha256:9f4c7a9531cec6941d6a9fd7fb70a4aeda24ea32800f578fd4099083f98b4e8a
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

# Backported from upstream commit 922fc3be9612f546ad0bcb87a9ad8c53031c98df (PR #922)
Patch1000:      1000-fix-sigchld-test-delay.patch
# Backported from upstream commit 8da8797452de04998c68e0fafa2d6ef48246626f (issue #975)
Patch1001:      1001-fix-comsub-pipe-output-truncation.patch

BuildRequires:  procps
BuildRequires:  tzdata

Provides:       /bin/ksh

Requires(post):   grep
Requires(postun): sed

%description
KornShell 93u+m is a maintained continuation of the AT&T KornShell (ksh93),
an interactive command interpreter and POSIX-compatible shell programming
language.

%prep
%autosetup -p1

%build
# Upstream uses the AST bin/package build tool rather than autotools/cmake/meson.
%set_build_flags
export CCFLAGS="%{optflags}"
bin/package make

%install
install -D -p -m 755 arch/*/bin/ksh %{buildroot}%{_bindir}/ksh
install -D -p -m 755 arch/*/bin/shcomp %{buildroot}%{_bindir}/shcomp
install -D -p -m 644 arch/*/man/man1/sh.1 %{buildroot}%{_mandir}/man1/ksh.1

%check
# Upstream regression test suite
bin/package test

%post
for s in %{_bindir}/ksh /bin/ksh; do
  grep -q "^${s}$" %{_sysconfdir}/shells 2>/dev/null || echo "$s" >> %{_sysconfdir}/shells
done || :

%postun
if [ "$1" -eq 0 ] && [ -f %{_sysconfdir}/shells ]; then
  sed -i -e '\|^%{_bindir}/ksh$|d' -e '\|^/bin/ksh$|d' %{_sysconfdir}/shells
fi || :

%files
%doc README.md NEWS
%license LICENSE.md COPYRIGHT
%{_bindir}/ksh
%{_bindir}/shcomp
%{_mandir}/man1/ksh.1*

%changelog
%autochangelog
