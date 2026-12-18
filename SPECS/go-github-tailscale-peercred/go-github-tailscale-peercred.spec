# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           peercred
%define go_import_path  github.com/tailscale/peercred
%define commit_id 35a0c7bd7edcd37323f9dc391a826dca04242346

Name:           go-github-tailscale-peercred
Version:        0+git20250107.35a0c7b
Release:        %autorelease
Summary:        Local socket peer credentials for Go
License:        BSD-3-Clause
URL:            https://github.com/tailscale/peercred
#!RemoteAsset:  sha256:61d7cce0741f10c481b87a385f375aa91e28389f51e1db4cadb94f1b14d61bc5
Source0:        https://github.com/tailscale/peercred/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(golang.org/x/sys/unix)

%description
Peercred retrieves operating-system credentials associated with the
other end of a local socket connection.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
