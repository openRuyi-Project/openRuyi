# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-smb2
%define go_import_path  github.com/cloudsoda/go-smb2
%define commit_id       0c5d69b697013cfde11d445c238567f5a90bd21c

Name:           go-github-cloudsoda-go-smb2
Version:        0+git20261212.0c5d69b
Release:        %autorelease
Summary:        SMB2 and SMB3 client for Go
License:        BSD-2-Clause
URL:            https://github.com/cloudsoda/go-smb2
#!RemoteAsset:  sha256:3f0d059a24cdd0df2f5d7c99c445a8e8010004a0f6e428e313d71a19025f93f6
Source0:        https://github.com/cloudsoda/go-smb2/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cloudsoda/sddl)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/geoffgarside/ber)
BuildRequires:  go(github.com/hashicorp/go-uuid)
BuildRequires:  go(github.com/jcmturner/aescts/v2)
BuildRequires:  go(github.com/jcmturner/dnsutils/v2)
BuildRequires:  go(github.com/jcmturner/gofork)
BuildRequires:  go(github.com/jcmturner/goidentity/v6)
BuildRequires:  go(github.com/jcmturner/gokrb5/v8)
BuildRequires:  go(github.com/jcmturner/rpc/v2)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(gopkg.in/yaml.v3)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements SMB2 and SMB3 network file access with support
for authentication, file operations, and security descriptors.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
