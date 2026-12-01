# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           vmtest
%define go_import_path  github.com/hugelgupf/vmtest
%define commit_id 5d9f3d34a58dc7b13bca786e8ac32d3e2ce4e95d

Name:           go-github-hugelgupf-vmtest
Version:        0+git20240307.5d9f3d3
Release:        %autorelease
Summary:        Virtual-machine test infrastructure for Go
License:        BSD-3-Clause
URL:            https://github.com/hugelgupf/vmtest
#!RemoteAsset:  sha256:a907261a25da055c5f8b5fea535f54b40649d49adcd56d641c465b94d9b0a999
Source0:        https://github.com/hugelgupf/vmtest/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# OBS does not provide a guest kernel or configured QEMU instance.
Patch2000:      2000-guard-unconfigured-vm-integration-tests.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Netflix/go-expect)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/u-root/gobusybox/src)
BuildRequires:  go(github.com/u-root/mkuimage)
BuildRequires:  go(github.com/u-root/u-root)
BuildRequires:  go(github.com/u-root/uio)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/tools)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/Netflix/go-expect)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/u-root/gobusybox/src)
Requires:       go(github.com/u-root/mkuimage)
Requires:       go(github.com/u-root/u-root)
Requires:       go(github.com/u-root/uio)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/tools)

%description
Vmtest provides QEMU configuration, guest utilities and test orchestration
for operating-system and boot tests.

%prep -a
# The Dagger-based CI runner is separate from the importable VM test libraries.
rm -rf tools

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
