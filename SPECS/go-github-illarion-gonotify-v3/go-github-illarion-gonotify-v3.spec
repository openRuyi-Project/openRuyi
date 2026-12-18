# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gonotify
%define go_import_path  github.com/illarion/gonotify/v3

Name:           go-github-illarion-gonotify-v3
Version:        3.0.2
Release:        %autorelease
Summary:        Linux inotify interface for Go
License:        MIT
URL:            https://github.com/illarion/gonotify
#!RemoteAsset:  sha256:773904d7420a5c2efe71044a729f145a2c63220d12068443dc72744b0dabbed4
Source0:        https://github.com/illarion/gonotify/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Gonotify exposes Linux filesystem change notifications through a Go
interface supporting watches, event delivery and cancellation.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
