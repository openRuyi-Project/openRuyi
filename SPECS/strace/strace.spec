# SPDX-FileCopyrightText: (C) 2025, 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025, 2026 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 0

Name:           strace
Version:        7.4
Release:        %autorelease
Summary:        Tracks and displays system calls associated with a running process
%if %{with tests}
License:        (LGPL-2.1-or-later) AND (GPL-2.0-or-later)
%else
License:        LGPL-2.1-or-later
%endif
URL:            http://strace.io/
VCS:            git:https://github.com/strace/strace.git
#!RemoteAsset:  sha256:0f25f761009ddf1da342570ee30ebcda48306a30a88c3689aa99f7ee8f4ec2b4
Source0:        https://strace.io/files/%{version}/strace-%{version}.tar.xz
BuildSystem:    autotools

# Keep the decoder aligned with this release's bundled Linux UAPI in both profiles.
BuildOption(conf):  --enable-bundled=yes
%if %{with tests}
BuildOption(conf):  --enable-install-tests=yes
%else
BuildOption(conf):  --enable-install-tests=no
%endif

BuildRequires:  xz
BuildRequires:  gzip
BuildRequires:  make
BuildRequires:  pkgconfig(libelf)
BuildRequires:  binutils-devel
BuildRequires:  pkgconfig(libselinux)

%if %{with tests}
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       sed
%endif

%description
The strace program intercepts and records the system calls called and
received by a running process.  Strace can print a record of each
system call, its arguments and its return value.  Strace is useful for
diagnosing problems and debugging, as well as for instructional
purposes.

Install strace if you need a tool to track the system calls made and
received by a process.

%install -a
%if %{with tests}
# Installed option checks read the configuration of the binary under test.
install -D -m 0644 src/config.h \
    %{buildroot}%{_libexecdir}/strace/src/config.h
%endif

%check
%make_build check || echo "+++ WARNING FAILED TESTS! +++"

%files
%if %{with tests}
%license tests/COPYING tests/GPL-2.0-or-later
%endif
%defattr(-,root,root)
%doc CREDITS README doc/README-linux-ptrace NEWS
%license COPYING LGPL-2.1-or-later
%{_bindir}/strace
%{_bindir}/strace-log-merge
%{_mandir}/man1/strace.1*
%{_mandir}/man1/strace-log-merge.1*
%if %{with tests}
%dir %{_libexecdir}/strace
%{_libexecdir}/strace/tests*/
%{_libexecdir}/strace/src/
%endif

%changelog
%autochangelog
