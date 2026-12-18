# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gopenpgp
%define go_import_path  github.com/ProtonMail/gopenpgp/v2

Name:           go-github-protonmail-gopenpgp-v2
Version:        2.9.0
Release:        %autorelease
Summary:        Go library for github.com/ProtonMail/gopenpgp/v2
License:        MIT
URL:            https://github.com/ProtonMail/gopenpgp
#!RemoteAsset:  sha256:5e1d30d341a7e3612218eea35707c71726fc4fa322747a93f7c9b0327d708d29
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Backport upstream compression test fix (#366/#373) for Go 1.27 zlib framing.
Patch0:         0001-test-fix-compression-tests-for-go-1.27.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-mime)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/ProtonMail/go-crypto)
Requires:       go(github.com/ProtonMail/go-mime)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/crypto)

%description
This package provides the Go library source for github.com/ProtonMail/gopenpgp/v2.

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
