# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           throttler
%define go_import_path  github.com/nozzle/throttler
%define commit_id       2ea982251481626167b7f83be1434b5c42540c1a

Name:           go-github-nozzle-throttler
Version:        0+git20261128.2ea9822
Release:        %autorelease
Summary:        Concurrency throttling waitgroup utility for Go
License:        MIT
URL:            https://github.com/nozzle/throttler
#!RemoteAsset:  sha256:8d79ff5e3d2bbd6fc86a61c57cabfb9116d073d7faf9706f8b8b1b37aa5270f7
Source0:        https://github.com/nozzle/throttler/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet checks on legacy example_test.go signature.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
throttler bridges sync.WaitGroup with bounded goroutine concurrency and error
collection for running batches of concurrent Go tasks.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
