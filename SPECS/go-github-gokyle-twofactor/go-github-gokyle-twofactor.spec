# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           twofactor
%define go_import_path  github.com/gokyle/twofactor
%define commit_id       1c5bbdea7a2ae7acd37f26a2da0bb344a8159346

Name:           go-github-gokyle-twofactor
Version:        0+git20261212.1c5bbde
Release:        %autorelease
Summary:        Two-factor authentication for Go
License:        MIT
URL:            https://github.com/gokyle/twofactor
#!RemoteAsset:  sha256:c4d4bb817ccb6b359676292dc491bf90bdefefafb9bc3d10e4f9d62a4f9fb584
Source0:        https://github.com/gokyle/twofactor/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/benbjohnson/clock)
BuildRequires:  go(rsc.io/qr)

Requires:       go(github.com/benbjohnson/clock)
Requires:       go(rsc.io/qr)

Provides:       go(%{go_import_path}) = %{version}

%description
Twofactor generates and validates HMAC-based and time-based one-time
passwords, including provisioning data for authenticator applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
