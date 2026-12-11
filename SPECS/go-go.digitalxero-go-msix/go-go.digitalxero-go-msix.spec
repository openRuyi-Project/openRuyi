# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-msix
%define go_import_path  go.digitalxero.dev/go-msix

Name:           go-go.digitalxero-go-msix
Version:        0.3.1
Release:        %autorelease
Summary:        MSIX package construction for Go
License:        MIT
URL:            https://github.com/digitalxero/go-msix
#!RemoteAsset:  sha256:4a79d78e0cbebc006abce1d60497831e9281e516458c5fecc6ae02796dda6afa
Source0:        https://github.com/digitalxero/go-msix/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(go.mozilla.org/pkcs7)
BuildRequires:  go(software.sslmate.com/src/go-pkcs12)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(go.mozilla.org/pkcs7)
Requires:       go(software.sslmate.com/src/go-pkcs12)

%description
This package constructs MSIX application packages and their metadata.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
