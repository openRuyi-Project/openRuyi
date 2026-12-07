# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit a39d958da8eb1ca6b582648f328408623f0a04e4

Name:           passt
Version:        0+git20261204.a39d958
Release:        %autorelease
Summary:        Plug A Simple Socket Transport
License:        GPL-2.0-or-later AND BSD-3-Clause
URL:            https://passt.top/passt
#!RemoteAsset:  sha256:156080a3260005ca99f428caa800c52e7e326d49ef55d9d8783992a01715eff3
Source:         https://passt.top/passt/snapshot/passt-%{commit}.tar.xz
BuildSystem:    autotools

BuildOption(prep):  -p1 -n %{name}-%{commit}
BuildOption(build):  VERSION=%{version}
BuildOption(install):  DESTDIR=%{buildroot}
BuildOption(install):  prefix=%{_prefix}

BuildRequires:  make

%description
Plug A Simple Socket Transport.

# No configure.
%conf

# No tests.
%check

%files
%doc README.md doc/demo.sh
%license LICENSES/GPL-2.0-or-later.txt
%license LICENSES/BSD-3-Clause.txt
%{_mandir}/man1/passt*
%{_mandir}/man1/pasta*
%{_mandir}/man1/pesto.1*
%{_bindir}/passt*
%{_bindir}/pasta*
%{_bindir}/pesto

%changelog
%autochangelog
