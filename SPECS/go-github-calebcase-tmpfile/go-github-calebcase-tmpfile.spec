# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tmpfile
%define go_import_path  github.com/calebcase/tmpfile

Name:           go-github-calebcase-tmpfile
Version:        1.0.3
Release:        %autorelease
Summary:        Automatically removed temporary files for Go
License:        MIT AND BSD-3-Clause
URL:            https://github.com/calebcase/tmpfile
#!RemoteAsset:  sha256:e7c241df2937aefecc0bf5098d796511e494ebce5d7baa7e14287be4e87fdfc2
Source0:        https://github.com/calebcase/tmpfile/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Tmpfile creates temporary files whose storage is released when all file
handles are closed, including when the application exits.

%files
%doc README.md
%license LICENSE LICENSE.golang
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
