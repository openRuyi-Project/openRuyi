# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-smbios
%define go_import_path  github.com/digitalocean/go-smbios
%define commit_id 390a4f403a8e94ca0acdcf609eb18eeae9d6d1ac

Name:           go-github-digitalocean-go-smbios
Version:        0+git20180907.390a4f4
Release:        %autorelease
Summary:        SMBIOS and DMI access for Go
License:        Apache-2.0
URL:            https://github.com/digitalocean/go-smbios
#!RemoteAsset:  sha256:f93cf47abbc2008c0eef0cd85bc593dd88eddc38193f274cd01c6bc4d62ba31f
Source0:        https://github.com/digitalocean/go-smbios/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp/cmp)

Provides:       go(%{go_import_path}) = %{version}

%description
This package locates and decodes System Management BIOS tables and
Desktop Management Interface structures.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
