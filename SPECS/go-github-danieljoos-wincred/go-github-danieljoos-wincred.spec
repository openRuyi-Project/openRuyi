# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           wincred
%define go_import_path  github.com/danieljoos/wincred

Name:           go-github-danieljoos-wincred
Version:        1.2.3
Release:        %autorelease
Summary:        Go bindings for the Windows Credential Manager API
License:        MIT
URL:            https://github.com/danieljoos/wincred
#!RemoteAsset:  sha256:d9cb4ee43c9621d7660eaaa394af074f18962ff213c4c343795ad8f3c81c5661
Source0:        https://github.com/danieljoos/wincred/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
wincred provides a Go wrapper around the Windows Credential Manager API
for reading, writing, and deleting stored Windows credentials.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
