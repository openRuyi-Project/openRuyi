# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           amqp
%define go_import_path  github.com/streadway/amqp

Name:           go-github-streadway-amqp
Version:        1.1.0
Release:        %autorelease
Summary:        AMQP 0-9-1 client library for Go
License:        BSD-2-Clause
URL:            https://github.com/streadway/amqp
#!RemoteAsset:  sha256:3f17e21201f9094bb1ce8eba7a3d8dfe466ff5eaa4c5dc1c6a8d472e686aba5a
Source0:        https://github.com/streadway/amqp/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip TestTLSHandshake which uses an embedded test certificate expired in 2024.
BuildOption(check):  -skip '^TestTLSHandshake$'

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/streadway/amqp implements an AMQP 0-9-1 client with RabbitMQ
extensions in Go.

%prep -a
# Remove standalone examples and legacy go-fuzz harness referencing golang.org/x/net/context.
rm -rf _examples spec fuzz.go

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
