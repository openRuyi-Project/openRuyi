# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jchzhou <zhoujiacheng@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tcping
Version:        2.1.0
Release:        %autorelease
Summary:        Check if a desired port is reachable via TCP
License:        MIT
URL:            https://github.com/mkirchner/tcping
VCS:            git:https://github.com/mkirchner/tcping.git
#!RemoteAsset:  sha256:b8aa427420fe00173b5a2c0013d78e52b010350f5438bf5903c1942cba7c39c9
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  make

%description
tcping attempts to complete a non-blocking TCP connection to a host and
port combination within a configurable timeout. It reports whether the
port is open, closed, or timed out and encodes the result in its exit
status.

%prep
%autosetup -n %{name}-%{version}

%build
%make_build CC="%{__cc}" CCFLAGS="%{optflags} %{build_ldflags} -Wall"

%install
install -Dpm 0755 tcping %{buildroot}%{_bindir}/tcping
install -Dpm 0644 man/tcping.1 %{buildroot}%{_mandir}/man1/tcping.1

%files
%doc README
%license LICENSE
%{_bindir}/tcping
%{_mandir}/man1/tcping.1*

%changelog
%autochangelog
