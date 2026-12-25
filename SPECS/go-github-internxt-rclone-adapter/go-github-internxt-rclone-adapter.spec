# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rclone-adapter
%define go_import_path  github.com/internxt/rclone-adapter

Name:           go-github-internxt-rclone-adapter
Version:        0.2.0
Release:        %autorelease
Summary:        Internxt Drive client for rclone
License:        MIT
URL:            https://github.com/internxt/rclone-adapter
#!RemoteAsset:  sha256:f33384b591844a3d3917a432483e366576f03e0ab6639faf66a2c7b218223df4
Source0:        https://github.com/internxt/rclone-adapter/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/image)

Provides:       go(%{go_import_path}) = %{version}

%description
This client implements the Internxt Drive operations used by rclone,
including login, encrypted transfers, listing, and file management.

%check -p
# GOPATH mode defaults to legacy mux behavior; tests use Go 1.22 method/path patterns.
export GODEBUG="${GODEBUG:+$GODEBUG,}httpmuxgo121=0"

%files
%doc README.MD
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
