# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-koofrclient
%define go_import_path  github.com/koofr/go-koofrclient
%define commit_id       cbd7fc9ad6a6cabae8df569f5d2be0e68e571a45

Name:           go-github-koofr-go-koofrclient
Version:        0+git20261212.cbd7fc9
Release:        %autorelease
Summary:        Koofr cloud storage client for Go
License:        MIT
URL:            https://github.com/koofr/go-koofrclient
#!RemoteAsset:  sha256:d87bc9737c26aadeb16fb5312032db8ab5229f362815f5567e38b8e246176efc
Source0:        https://github.com/koofr/go-koofrclient/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: pass the current file-copy options
Patch2000:      2000-pass-file-copy-options.patch

# This suite requires a live Koofr account, API endpoint, and writable remote directory.
BuildOption(check):  -skip '^TestKoofrclient$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/koofr/go-httpclient)
BuildRequires:  go(github.com/onsi/ginkgo)
BuildRequires:  go(github.com/onsi/gomega)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides Go access to Koofr cloud storage, including file
management, transfer, and account operations.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
