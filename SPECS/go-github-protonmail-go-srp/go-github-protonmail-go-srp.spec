# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-srp
%define go_import_path  github.com/ProtonMail/go-srp

Name:           go-github-protonmail-go-srp
Version:        0.0.7
Release:        %autorelease
Summary:        Secure Remote Password authentication for Go
License:        MIT
URL:            https://github.com/ProtonMail/go-srp
#!RemoteAsset:  sha256:cc1d11b2a04587fa08dbe1eca3893e758051d9d839959c5dd7df088aea97accc
Source0:        https://github.com/ProtonMail/go-srp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/bcrypt)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-crypto/openpgp)
BuildRequires:  go(github.com/cronokirby/saferith)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(golang.org/x/crypto)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements the Secure Remote Password protocol used for
Proton account authentication, including password proofs and verification.

%prep -a
# The Windows DLL entry point is not part of the reusable Go library.
rm -rf dist/windows

%install -a
# Retain binary fixtures for tests, but exclude them from the installed source payload.
rm -f "%{buildroot}%{go_sys_gopath}/%{go_import_path}/windows/win_wrapper/Srp/GoSrp.dll"
rm -f "%{buildroot}%{go_sys_gopath}/%{go_import_path}/windows/win_wrapper/Srp/lib/GoSrp.dll"

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
