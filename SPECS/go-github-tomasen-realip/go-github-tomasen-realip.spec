# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           realip
%define go_import_path  github.com/tomasen/realip
%define commit_id       f0c99a92ddcedd3964a269d23c8e89d9a9229be6

Name:           go-github-tomasen-realip
Version:        0+git20261128.f0c99a9
Release:        %autorelease
Summary:        Real client IP extraction helper for Go HTTP handlers
License:        MIT
URL:            https://github.com/tomasen/realip
#!RemoteAsset:  sha256:ac555678b1a2d4b29027838d636a4cf7dcff7cc0afaadd3a1ff9b29671bad9e3
Source0:        https://github.com/tomasen/realip/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/tomasen/realip provides helpers for extracting the real client IP
address from net/http requests using X-Forwarded-For, X-Real-IP, and RemoteAddr.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
