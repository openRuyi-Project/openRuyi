# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           Proton-API-Bridge
%define go_import_path  github.com/rclone/Proton-API-Bridge

Name:           go-github-rclone-proton-api-bridge
Version:        1.0.5
Release:        %autorelease
Summary:        Proton Drive API bridge for Go
License:        MIT
URL:            https://github.com/rclone/Proton-API-Bridge
#!RemoteAsset:  sha256:3560fc205344bc4f83b6bf007061e58d76b26f3f7c0d4d8bfe8ee128be28e123
Source0:        https://github.com/rclone/Proton-API-Bridge/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/ProtonMail/bcrypt)
BuildRequires:  go(github.com/ProtonMail/gluon)
BuildRequires:  go(github.com/ProtonMail/go-crypto)
BuildRequires:  go(github.com/ProtonMail/go-crypto/openpgp/packet)
BuildRequires:  go(github.com/ProtonMail/go-srp)
BuildRequires:  go(github.com/ProtonMail/gopenpgp/v3)
BuildRequires:  go(github.com/PuerkitoBio/goquery)
BuildRequires:  go(github.com/andybalholm/cascadia)
BuildRequires:  go(github.com/bradenaw/juniper)
BuildRequires:  go(github.com/cloudflare/circl)
BuildRequires:  go(github.com/cronokirby/saferith)
BuildRequires:  go(github.com/emersion/go-message)
BuildRequires:  go(github.com/emersion/go-vcard)
BuildRequires:  go(github.com/go-resty/resty/v2)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/rclone/go-proton-api)
BuildRequires:  go(github.com/relvacode/iso8601)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/semaphore)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides Proton Drive authentication, encrypted file transfers,
and file management through Proton's API.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
