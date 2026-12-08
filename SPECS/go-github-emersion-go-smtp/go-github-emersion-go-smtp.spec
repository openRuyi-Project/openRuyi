# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-smtp
%define go_import_path  github.com/emersion/go-smtp

Name:           go-github-emersion-go-smtp
Version:        0.25.0
Release:        %autorelease
Summary:        SMTP client and server library for Go
License:        MIT
URL:            https://github.com/emersion/go-smtp
#!RemoteAsset:  sha256:f6452bfada3b939bb0f5c4167775a5dd6a364b93a060b49f6ab3a4213bbbf4f8
Source0:        https://github.com/emersion/go-smtp/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/emersion/go-sasl)

Provides:       go(github.com/emersion/go-smtp) = %{version}

Requires:       go(github.com/emersion/go-sasl)

%description
Go-smtp implements SMTP and ESMTP clients and servers, including common SMTP
extensions, authentication through go-sasl, UTF-8 messages, and LMTP support.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
